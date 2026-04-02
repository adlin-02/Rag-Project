# data_ingest.py
import pandas as pd

# -----------------------------
# Dataset Ingestion (MCP)
# -----------------------------
def ingest_dataset(source_type, path):
    if source_type in ["gdrive"]:
        return pd.read_csv(path)
    else:
        raise ValueError("Unsupported source")

# -----------------------------
# Stats Summary
# -----------------------------
def summarize_stats(df_chunk):
    return {
        "rows": len(df_chunk),
        "unique_vms": df_chunk["vm_id"].nunique(),
        "avg_cpu": round(df_chunk["cpu_util_pct"].mean(), 2),
        "max_cpu": round(df_chunk["cpu_util_pct"].max(), 2),
        "avg_memory": round(df_chunk["memory_util_pct"].mean(), 2),
        "avg_cost": round(df_chunk["total_cost"].mean(), 2),
    }

def stats_to_nlp_summary(stats):
    return (
        f"{stats['rows']} rows across {stats['unique_vms']} VMs | "
        f"Avg CPU {stats['avg_cpu']}%, Max CPU {stats['max_cpu']}% | "
        f"Avg memory {stats['avg_memory']}% | "
        f"Avg cost ${stats['avg_cost']}"
    )

# -----------------------------
# Semantic Chunking (LLM-sense)
# -----------------------------
def generate_semantic_chunks(df, cpu_change_threshold=25):
    df = df.sort_values(["vm_id", "timestamp"])
    chunks, current = [], []
    prev_vm, prev_cpu = None, None

    for _, row in df.iterrows():
        if prev_vm is not None:
            cpu_jump = abs(row["cpu_util_pct"] - prev_cpu)
            if (
                row["vm_id"] != prev_vm
                or cpu_jump > cpu_change_threshold
                or row["cpu_util_pct"] < 5  # treat as idle event
            ):
                if current:
                    chunks.append(pd.DataFrame(current))
                    current = []
        current.append(row)
        prev_vm = row["vm_id"]
        prev_cpu = row["cpu_util_pct"]

    if current:
        chunks.append(pd.DataFrame(current))
    return chunks

def generate_chunk_summaries(df):
    return [
        stats_to_nlp_summary(summarize_stats(chunk))
        for chunk in generate_semantic_chunks(df)
    ]
