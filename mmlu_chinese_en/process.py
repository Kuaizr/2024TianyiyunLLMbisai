import pandas as pd
import json, re
df = pd.read_parquet('data/validation-00000-of-00001.parquet')

print(df.head())
print(df.columns)

for i in range(len(df)):
    id = df.iloc[i]['id']
    if "abstract_algebra" in id or "math" in id:
        question = df.iloc[i]['q_chinese']
        A = df.iloc[i]['a_chinese']
        B = df.iloc[i]['b_chinese']
        C = df.iloc[i]['c_chinese']
        D = df.iloc[i]['d_chinese']
        question = question + ": A. "+A+". B. "+B+". C. "+C+". D. "+D + " ."
        answers = ["A", "B", "C", "D"]
        answer = answers[int(df.iloc[i]['mmlu_answer'])]

        with open(f"../math_data/mmlu_chinese_en_validation.jsonl", "a") as f:
            text = json.dumps({"input": question, "output": answer, "analysis": ""},ensure_ascii=False)+"\n"
            f.write(text)