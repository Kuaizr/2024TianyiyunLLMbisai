path = "TAL-SCQ5K-CN"
import os
import json

with open(os.path.join(path, "train.jsonl"), "r", encoding="utf-8") as f:
    train_data = [json.loads(line) for line in f.readlines()]

with open(os.path.join(path, "test.jsonl"), "r", encoding="utf-8") as f:
    test_data = [json.loads(line) for line in f.readlines()]

for item in train_data:
    question = item["problem"]
    choices = [  ans[0]["aoVal"] + ". " + ans[0]["content"] + " " for ans in item["answer_option_list"] ]
    question = question + ": " + "".join(choices)
    answer = item["answer_value"]
    analysis = "".join(item["answer_analysis"])
    with open(f"../math_data/TAL-SCQ5K-CN_train.jsonl", "a") as f:
        text = json.dumps({"input": question, "output": answer, "analysis": ""},ensure_ascii=False)+"\n"
        f.write(text)

for item in test_data:
    question = item["problem"]
    choices = [  ans[0]["aoVal"] + ". " + ans[0]["content"] + " " for ans in item["answer_option_list"] ]
    question = question + ": " + "".join(choices)
    answer = item["answer_value"]
    analysis = "".join(item["answer_analysis"])
    with open(f"../math_data/TAL-SCQ5K-CN_test.jsonl", "a") as f:
        text = json.dumps({"input": question, "output": answer, "analysis": ""},ensure_ascii=False)+"\n"
        f.write(text)
