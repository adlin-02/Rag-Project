import os
from langchain_openai import ChatOpenAI
from langchain.evaluation import load_evaluator, EvaluatorType
import streamlit as st

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found")

# Groq Llama (faster + your .env has it)
llm = ChatOpenAI(
    model="llama-3.1-8b-instant",
    temperature=0,
    base_url="https://api.groq.com/openai/v1",
    api_key=GROQ_API_KEY
)

def evaluate_answer(question: str, generated_answer: str, ground_truth: str) -> dict:
    """ALL evaluators"""
    results = {}
    
    try:
        # 1. QA Correctness (needs reference + input)
        qa_eval = load_evaluator(EvaluatorType.QA, llm=llm)
        results["qa_correctness"] = qa_eval.evaluate_strings(
            prediction=generated_answer,
            reference=ground_truth,
            input=question
        )
        
        # 2. Relevance (needs input)
        relevance_eval = load_evaluator(
            EvaluatorType.CRITERIA, 
            criteria="relevance",
            llm=llm
        )
        results["relevance"] = relevance_eval.evaluate_strings(
            prediction=generated_answer,
            input=question
        )
        
        # 3. Coherence (needs input)
        coherence_eval = load_evaluator(
            EvaluatorType.CRITERIA, 
            criteria="coherence",
            llm=llm
        )
        results["coherence"] = coherence_eval.evaluate_strings(
            prediction=generated_answer,
            input=question
        )
        
        # 4. Conciseness (needs input)
        conciseness_eval = load_evaluator(
            EvaluatorType.CRITERIA, 
            criteria="conciseness", 
            llm=llm
        )
        results["conciseness"] = conciseness_eval.evaluate_strings(
            prediction=generated_answer,
            input=question
        )
        
        # 5. Helpfulness (needs input)
        helpfulness_eval = load_evaluator(
            EvaluatorType.CRITERIA, 
            criteria="helpfulness",
            llm=llm
        )
        results["helpfulness"] = helpfulness_eval.evaluate_strings(
            prediction=generated_answer,
            input=question
        )
        
    except Exception as e:
        st.error(f"Evaluation failed: {str(e)}")
        # Fallback scores
        results = {"No evaluation scores"}
    
    return results
