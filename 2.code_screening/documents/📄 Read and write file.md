# merge all test files
```python
import os
def merge_all_txt_files(input_dir):
    all_text_lines = []

    for dirpath, dirnames, filenames in os.walk(input_dir):
        for filename in filenames:
            if filename.lower().endswith('.txt'):
                with open(os.path.join(dirpath, filename), 'r', encoding='utf-8') as f:
                    lines = [line.strip() for line in f.readlines()]
                    all_text_lines.extend(lines)

    return all_text_lines
```
# ✅ Using glob + os.path:
```python
import glob
import os

# Define your directory path
directory_path = "/path/to/your/folder"  # 🔁 Replace with your actual path

# Search for all .txt files
for file_path in glob.glob(os.path.join(directory_path, "*.txt")):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            print(f"\n--- {os.path.basename(file_path)} ---")
            print(content)
    except Exception as e:
        print(f"❌ Failed to read {file_path}: {e}")
```


# 📄 Read & Write a TXT file

```python
# 📄 Read a TXT file
with open('file.txt', 'r', encoding='utf-8') as f:
    text_data = f.read()

# 📄 Write a TXT file
with open('output.txt', 'w', encoding='utf-8') as f:
    f.write(text_data)
```

# 📦 Read & Write a JSON file
```python
import json
# 📦 Read a JSON file
with open('file.json', 'r', encoding='utf-8') as f:
    json_data = json.load(f)

# 📦 Write a JSON file
with open('output.json', 'w', encoding='utf-8') as f:
    json.dump(json_data, f, ensure_ascii=False, indent=4)
```

# 📑 Read & Write a JSONL file
```python
import jsonlines
# 📑 Read a JSONL file
jsonl_data = []
with jsonlines.open('file.jsonl', mode='r') as reader:
    for obj in reader:
        jsonl_data.append(obj)

# 📑 Write a JSONL file
with jsonlines.open('output.jsonl', mode='w') as writer:
    writer.write_all(jsonl_data)
```



# 📥 Read CSV & TSV using Pandas

```python
import pandas as pd
# 📥 Read CSV & TSV
csv_df = pd.read_csv('file.csv')
tsv_df = pd.read_csv('file.tsv', sep='\t')

# 📤 Write CSV & TSV
csv_df.to_csv('output.csv', index=False)
tsv_df.to_csv('output.tsv', sep='\t', index=False)
```

# 📥 Read & Write a CSV file

```python
import csv
# 📥 Read a CSV file
with open('file.csv', 'r', newline='', encoding='utf-8') as f:
    reader = csv.reader(f)
    csv_data = [row for row in reader]

# 📤 Write a CSV file
with open('output.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerows(csv_data)
```

# 📥 Read & Write a TSV file
```python
# 📥 Read a TSV file
import csv
with open('file.tsv', 'r', newline='', encoding='utf-8') as f:
    reader = csv.reader(f, delimiter='\t')
    tsv_data = [row for row in reader]

# 📤 Write a TSV file
with open('output.tsv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f, delimiter='\t')
    writer.writerows(tsv_data)
```


# 🎵 Read and Write a WAV file
```python
# 🎵 Read a WAV file
import wave
with wave.open('file.wav', 'rb') as wf:
    wav_params = wf.getparams()
    wav_frames = wf.readframes(wav_params.nframes)

# 🎵 Write a WAV file
import wave
with wave.open('output.wav', 'wb') as wf:
    wf.setparams(wav_params)
    wf.writeframes(wav_frames)
```