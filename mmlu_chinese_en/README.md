---
dataset_info:
  features:
  - name: q_chinese
    dtype: string
  - name: q_english
    dtype: string
  - name: a_chinese
    dtype: string
  - name: b_chinese
    dtype: string
  - name: c_chinese
    dtype: string
  - name: d_chinese
    dtype: string
  - name: a_english
    dtype: string
  - name: b_english
    dtype: string
  - name: c_english
    dtype: string
  - name: d_english
    dtype: string
  - name: id
    dtype: string
  - name: mmlu_answer
    dtype: int64
  splits:
  - name: train
    num_bytes: 197251
    num_examples: 271
  - name: validation
    num_bytes: 1177403
    num_examples: 1421
  - name: test
    num_bytes: 10838233
    num_examples: 13165
  download_size: 7433679
  dataset_size: 12212887
configs:
- config_name: default
  data_files:
  - split: train
    path: data/train-*
  - split: validation
    path: data/validation-*
  - split: test
    path: data/test-*
---
