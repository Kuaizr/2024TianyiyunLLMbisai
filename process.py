import os
import json
import random
from datasketch import MinHash, MinHashLSH
from collections import defaultdict
import numpy as np
from scipy.stats import entropy

# 设置随机种子
random.seed(42)

# 目标文件夹路径
folder_path = 'math_data'

# 合并所有文件的数据
def merge_files(folder_path):
    data_list = []
    for filename in os.listdir(folder_path):
        if filename.endswith('.jsonl'):
            file_path = os.path.join(folder_path, filename)
            with open(file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    try:
                        data = json.loads(line)
                        if "input" in data and "output" in data:
                            cleaned_data = {"input": data["input"], "output": data["output"]}
                            data_list.append(cleaned_data)
                    except json.JSONDecodeError:
                        continue
    return data_list

# 数据去重，使用MinHash
def deduplicate_data(data_list):
    lsh = MinHashLSH(threshold=0.9, num_perm=128)
    unique_data = []
    signatures = {}
    
    for idx, data in enumerate(data_list):
        m = MinHash(num_perm=128)
        text = data["input"] + data["output"]
        for shingle in text:
            m.update(shingle.encode('utf-8'))
        if not lsh.query(m):
            lsh.insert(str(idx), m)
            unique_data.append(data)
    return unique_data

# 去除异常数据，根据KL散度
def remove_outliers(data_list):
    outputs = [data["output"] for data in data_list]
    output_counts = defaultdict(int)
    for output in outputs:
        output_counts[output] += 1
    total = len(outputs)
    probs = {k: v / total for k, v in output_counts.items()}
    
    # 计算每个样本的KL散度
    kl_divergences = []
    for data in data_list:
        p = probs[data["output"]]
        if p == 0:
            kl_divergences.append(float('inf'))
        else:
            kl = entropy([p, 1 - p], [0.5, 0.5])
            kl_divergences.append(kl)
    
    # 计算阈值，例如使用均值加3倍标准差
    threshold = np.mean(kl_divergences) + 3 * np.std(kl_divergences)
    filtered_data = [data for i, data in enumerate(data_list) if kl_divergences[i] < threshold]
    return filtered_data

# 划分训练集和验证集
def split_dataset(data_list, train_ratio=0.9):
    random.shuffle(data_list)
    split_point = int(len(data_list) * train_ratio)
    train_set = data_list[:split_point]
    val_set = data_list[split_point:]
    return train_set, val_set

# 保存为JSONL文件
def save_jsonl(data, filepath):
    with open(filepath, 'w', encoding='utf-8') as f:
        for item in data:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')

# 主函数
def main():
    # 合并文件
    merged_data = merge_files(folder_path)
    print(f"合并后的数据总量: {len(merged_data)}")
    
    # 去重
    unique_data = deduplicate_data(merged_data)
    print(f"去重后的数据总量: {len(unique_data)}")
    
    # 去除异常数据
    clean_data = remove_outliers(unique_data)
    print(f"去除异常数据后的总量: {len(clean_data)}")
    
    # 划分数据集
    train_set, val_set = split_dataset(clean_data, train_ratio=0.9)
    print(f"训练集数量: {len(train_set)}")
    print(f"验证集数量: {len(val_set)}")
    
    # 保存数据
    save_jsonl(train_set, 'train_set.jsonl')
    save_jsonl(val_set, 'val_set.jsonl')
    print("数据保存完成。")

if __name__ == "__main__":
    main()