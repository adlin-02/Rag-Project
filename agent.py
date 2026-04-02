# agent.py

import os
import signal
import time
from typing import List
from dotenv import load_dotenv
load_dotenv()

from litellm import RateLimitError

# -----------------------------------
# WINDOWS SIGNAL PATCH (must run BEFORE crewai import)
# -----------------------------------
if os.name == "nt":
    for sig_name in ["SIGTSTP", "SIGCONT", "SIGHUP", "SIGUSR1", "SIGUSR2"]:
        if not hasattr(signal, sig_name):
            setattr(signal, sig_name, signal.SIGTERM)

# Now it is safe to import crewai
from crewai import Agent, Task, Crew
from crewai.llm import LLM

# -----------------------------------
# Disable CrewAI features (optional)
# -----------------------------------
os.environ["CREWAI_DISABLE_TRACING"] = "true"
os.environ["CREWAI_DISABLE_EVENTS"] = "true"
os.environ["CREWAI_DISABLE_SIGNAL_HANDLERS"] = "true"

# -----------------------------------
# CHECK GROQ KEY (DO NOT OVERWRITE)
# -----------------------------------
groq_key = os.environ.get("GROQ_API_KEY")

# -----------------------------------
# LLM configuration
# -----------------------------------
llm = LLM(
    model="groq/llama-3.1-8b-instant",
    temperature=0.1,  # keep answers crisp
)

# Shared rules
RULES = """
You analyze VM telemetry + cost.

utilization_score (0–100):
- <20 = cold
- 20–70 = healthy
- >70 = hot.

Idle: CPU <5% most of the time with low IO.
Under-used: utilization_score <30 for several points and high total_cost.
Hot: CPU or memory >70–80% often.

Compare only with same environment + vm_size.
Prefer actions that cut cost without pushing utilization above ~80%.

KEEP ALL ANSWERS SHORT: 2 bullets per agent MAX.
"""

def run_finops_agents(chunked_summaries: List[str], user_query: str) -> str:
    # Keep context tight
    summary_text = "\n".join(chunked_summaries[:3])

    # 3 specialized agents
    rightsizing_agent = Agent(
        role="Rightsizing Analyst",
        goal="Identify VMs to resize up/down.",
        backstory="VM sizing expert: CPU, memory, cost optimization.",
        llm=llm,
        verbose=False,
    )

    anomaly_agent = Agent(
        role="Anomaly Spotter", 
        goal="Find cost/utilization anomalies.",
        backstory="Pattern recognition specialist for spend spikes.",
        llm=llm,
        verbose=False,
    )

    scheduling_agent = Agent(
        role="Scheduling Optimizer",
        goal="Suggest shutdowns and schedules.",
        backstory="Idle elimination and off-hours scheduling expert.",
        llm=llm,
        verbose=False,
    )

    # 3 focused tasks
    rightsizing_task = Task(
        description=f"{RULES}\n\nFocus: RIGHTSIZING only.\nSummaries:\n{summary_text}\nQuestion: {user_query}\n\n**1 bullet**: VM pattern + resize action.",
        expected_output="1 short resize bullet.",
        agent=rightsizing_agent,
    )

    anomaly_task = Task(
        description=f"{RULES}\n\nFocus: ANOMALIES only.\nSummaries:\n{summary_text}\nQuestion: {user_query}\n\n**1 bullet**: Issue + impact.",
        expected_output="1 short anomaly bullet.",
        agent=anomaly_agent,
    )

    scheduling_task = Task(
        description=f"{RULES}\n\nFocus: SCHEDULING only.\nSummaries:\n{summary_text}\nQuestion: {user_query}\n\n**1 bullet**: Shutdown/schedule actions.",
        expected_output="1 short schedule bullet.",
        agent=scheduling_agent,
    )

    # Execute each agent individually (faster than full Crew)
    try:
        rightsizing_result = rightsizing_task.execute_sync(agent=rightsizing_agent)
        anomaly_result = anomaly_task.execute_sync(agent=anomaly_agent)
        scheduling_result = scheduling_task.execute_sync(agent=scheduling_agent)
    except RateLimitError:
        time.sleep(8)
        # Retry once
        rightsizing_result = rightsizing_task.execute_sync(agent=rightsizing_agent)
        anomaly_result = anomaly_task.execute_sync(agent=anomaly_agent)
        scheduling_result = scheduling_task.execute_sync(agent=scheduling_agent)

    # Combine into crisp format
    combined = f"""
**🤖 3-Agent FinOps Analysis**

**RIGHTSIZING** {rightsizing_result}\n
**ANOMALIES** {anomaly_result}\n
**SCHEDULING** {scheduling_result}

"""
    
    return combined.strip()
