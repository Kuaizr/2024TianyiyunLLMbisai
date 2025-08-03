
file = "gaokao_bench/Multiple-choice_Questions/2010-2022_Math_II_MCQs.csv"
import pandas as pd
import json, re

def remove_number_and_score(text):
    # 使用正则表达式匹配开头的序号（可能包含分数，支持中文和英文括号）
    pattern = r'^\d+\.\s*([（(]\d+\s*分[）)]\s*)?'
    # 替换匹配的部分为空字符串
    result = re.sub(pattern, '', text)
    return result

data = pd.read_csv(file)
for idx in data.index.to_list():
    question = remove_number_and_score(data.loc[idx,"question"])
    answer = data.loc[idx,"answer"]
    analysis = data.loc[idx,"analysis"]
    with open(f"../math_data/2010-2022_Math_II_MCQs.jsonl", "a") as f:
        text = json.dumps({"input": question, "output": answer, "analysis": analysis},ensure_ascii=False)+"\n"
        f.write(text)