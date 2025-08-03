
path = "test"
# 找到path中所有文件名字符串中带math这个字符串的csv文件路径，打开
import os
import json
files = [ os.path.join(path, file) for file in os.listdir(path) if "math" in file]
import pandas as pd
for file in files:
    data = pd.read_csv(file)
    for idx in data.index.to_list():
        question = data.loc[idx,"Question"]
        A = data.loc[idx,"A"]
        B = data.loc[idx,"B"]
        C = data.loc[idx,"C"]
        D = data.loc[idx,"D"]
        question = question + ": A. "+A+". B. "+B+". C. "+C+". D. "+D + " ."
        answer = data.loc[idx,"Answer"]
        with open(f"../math_data/{path}_cmmlu.jsonl", "a") as f:
            text = json.dumps({"input": question, "output": answer},ensure_ascii=False)+"\n"
            f.write(text)