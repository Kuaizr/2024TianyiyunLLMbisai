import pandas as pd
import json, re
df = pd.read_parquet('data/train-00000-of-00001.parquet')

def remove_number_and_score(text):
    # 使用正则表达式匹配开头的序号（可能包含分数，支持中文和英文括号）
    pattern = r'^\d+\.\s*([（(]\d+\s*分[）)]\s*)?'
    # 替换匹配的部分为空字符串
    result = re.sub(pattern, '', text)
    return result

for i in range(len(df)):
    question = remove_number_and_score(df.iloc[i]['instruction'])
    analysis = df.iloc[i]['output'].strip()
    answer = analysis[-2]
    if answer in ['A','B','C','D']:
        with open("../math_data/Math-Premium_Gaokao_CoT.jsonl", "a") as f:
            text = json.dumps({"input": question, "output": answer, "analysis": analysis},ensure_ascii=False)+"\n"
            f.write(text)