#!/usr/bin/env python3
"""MiMo Data Analyst - Query data with natural language."""
import os, sys, pandas as pd
from openai import OpenAI

client = OpenAI(api_key=os.getenv("MIMO_API_KEY"), base_url="https://api.xiaomimimo.com/v1")

def analyze(file_path, question):
    df = pd.read_csv(file_path)
    schema = f"Columns: {list(df.columns)}\nShape: {df.shape}\nSample:\n{df.head().to_string()}"
    resp = client.chat.completions.create(model="mimo-v2.5-pro", messages=[
        {"role": "system", "content": "Generate pandas code. Output ONLY code."},
        {"role": "user", "content": f"Dataset:\n{schema}\n\nQuestion: {question}"}])
    code = resp.choices[0].message.content.strip().strip("`").replace("python", "")
    print(f"Code:\n{code}\n"); exec(code)

if __name__ == "__main__":
    if len(sys.argv) < 3: print("Usage: python analyst.py data.csv 'question'"); sys.exit(1)
    analyze(sys.argv[1], sys.argv[2])
