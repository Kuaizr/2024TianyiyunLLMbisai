---
dataset_info:
  features:
  - name: instruction
    dtype: string
  - name: input
    dtype: string
  - name: output
    dtype: string
  - name: reflection_response
    dtype: string
  - name: generation_system_prompt
    dtype: string
  - name: source
    dtype: string
  - name: system
    dtype: string
  splits:
  - name: train
    num_bytes: 5227306
    num_examples: 432
  download_size: 655672
  dataset_size: 5227306
configs:
- config_name: default
  data_files:
  - split: train
    path: data/train-*
---
