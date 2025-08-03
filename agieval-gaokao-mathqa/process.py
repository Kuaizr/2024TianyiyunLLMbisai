import pandas as pd
import json
df = pd.read_parquet('data/test-00000-of-00001-31399d80475862e0.parquet')

for i in range(len(df)):
    question = df.iloc[i]['query']
    answer_idx = df.iloc[i]['gold'][0]
    choices = [ item[1]+". "+item[3:] for item in df.iloc[i]['choices']]
    input = ""
    if "选项" in question:
        input = "<_user>" + question.replace("选项：", "：").replace("答案：从A到D, 我们应选择", ".").replace("问题：", "")
    else:
        input = question+" "+  "" + "".join(choices)
    output = choices[answer_idx]
    with open("../math_data/agieval-gaokao-mathqa.jsonl", "a") as f:
        text = json.dumps({"input": input, "output": output},ensure_ascii=False)+"\n"
        f.write(text)