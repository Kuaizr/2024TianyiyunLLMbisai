import csv

path = "test"

import os
import json
files = [ os.path.join(path, file) for file in os.listdir(path) if "math" in file or "abstract_algebra" in file]
print(files)

for file in files:
    with open(file, 'r', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        data = list(reader)
    
        for row in data:
            question = row[0]
            A = row[1]
            B = row[2]
            C = row[3]
            D = row[4]
            answer = row[5]
            question = question + ": A. "+A+". B. "+B+". C. "+C+". D. "+D + " ."
            with open(f"../../math_data/{path}_mmlu_chinese.jsonl", "a") as f:
                text = json.dumps({"input": question, "output": answer, "analysis":""},ensure_ascii=False)+"\n"
                f.write(text)