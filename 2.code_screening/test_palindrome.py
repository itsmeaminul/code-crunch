import os
import json

# check palindrome function
def is_palindrome(s):
    # normalized input string
    normalized_s = ''.join(char.lower() for char in s if char.isalnum())

    return normalized_s == normalized_s[::-1]

# Test the is_palindrome function
# print(is_palindrome("maD.2am"))

# merge all test files 
def merge_all_txt_files(input_dir):
    all_text_lines = []

    for dirpath, dirnames, filenames in os.walk(input_dir):
        for filename in filenames:
            if filename.lower().endswith('.txt'):
                with open(os.path.join(dirpath, filename), 'r', encoding='utf-8') as f:
                    lines = [line.strip() for line in f.readlines()]
                    all_text_lines.extend(lines)

    return all_text_lines

# test merge_al_txt_files function
# print(merge_al_txt_files("input"))

if __name__ == "__main__":
    INPUT_DIR = "input"
    OUTPUT_DIR = "output"
    MERGED_FILE_NAME = "merged_output_v2.txt"
    
    merged_file_path = os.path.join(OUTPUT_DIR, MERGED_FILE_NAME)
    json_output_path = os.path.join(OUTPUT_DIR, "result.json")

    all_text_lines = merge_all_txt_files(input_dir=INPUT_DIR)
    # print(all_text_lines)

    # save merge text in a file
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(merged_file_path, 'w', encoding='utf-8') as out_file:
        for line in all_text_lines:
            status = "Palindrome" if is_palindrome(line) else "Not Palindrome"
            out_file.write(line + ": " + status + '\n')

    palindrome_result = {}
    for line in all_text_lines:
        result = "Palindrome" if is_palindrome(line) else "Note Palindrome"
        palindrome_result[line] = result
    
    # print(palindrome_result)
    with open(json_output_path, 'w', encoding='utf-8') as json_file:
        json.dump(palindrome_result, json_file, indent=4, ensure_ascii=False)
    
    print(f"\nResult saved to: {json_output_path}")

    # read the saved json file
    with open(os.path.join(OUTPUT_DIR, "result.json"), 'r', encoding='utf-8') as f:
        data = json.load(f)
    print(data)

    # read saved txt file
    with open(merged_file_path, 'r', encoding='utf-8') as f:
        result = f.read()
    print(result)