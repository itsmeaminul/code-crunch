import os
import json

# Check Plaindrome function
def is_palindrome(s):
    # normalized the input string
    normalized_s = ''.join(char.lower() for char in s if char.isalnum())

    return normalized_s == normalized_s[::-1]

# Test is_palindrome function
# print(is_palindrome("maD.am"))




# merge all txt files
def merged_all_txt_files(input_dir):
    all_text_lines = []

    for dirpath, dirnames, filenames in os.walk(input_dir):
        for filename in filenames:
            if filename.lower().endswith('.txt'):
                with open(os.path.join(dirpath, filename), 'r', encoding='utf-8') as f:
                    # Strip newline and whitespace
                    lines = [line.strip() for line in f.readlines()]
                    all_text_lines.extend(lines)
    
    return all_text_lines





if __name__ == "__main__":
    INPUT_DIR = "input"
    OUTPUT_DIR = "output"
    MERGED_FILE_NAME = "merged_output.txt"
    merged_file_path = os.path.join(OUTPUT_DIR, MERGED_FILE_NAME)
    json_output_path = os.path.join(OUTPUT_DIR, "palindrome_result.json")

    all_text_lines = merged_all_txt_files(input_dir=INPUT_DIR)
    # print(all_text_lines)
    
    # save merge text in a file
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(merged_file_path, 'w', encoding='utf-8') as out_file:
        for line in all_text_lines:
            # out_file.write(line if line.endswith('\n') else line + '\n')
            out_file.write(line + '\n')


    # print(f"Merged file saved to: {merged_file_path}")
    # # for i, line in enumerate(all_text_lines):
    # for line in all_text_lines:
    #     line = line.strip()
    #     palindrome = is_palindrome(line)
    #     if palindrome:
    #         print(f"{line}: ✅ Plaindrome.\n")
    #     else:
    #         print(f"{line}: ❌ Not Palindrome.\n")

    palindrome_result = {}

    for line in all_text_lines:
        # stripped_line = line.strip()
        # if stripped_line:
        #     result = "Palindrome" if is_palindrome(stripped_line) else "Not Palindrome"
        #     palindrome_result[stripped_line] = result
        result = "Palindrome" if is_palindrome(line) else "Not Palindrome"
        palindrome_result[line] = result

    # save as JSON file
    with open(json_output_path, 'w', encoding='utf-8') as json_file:
        json.dump(palindrome_result, json_file, indent=4, ensure_ascii=False)

    print(f"\n Results saveed to: {json_output_path}")
    

    
    # Extra
    # read a json file
    with open (json_output_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    print(data)

    for line, status in data.items():
        print(f"{line}: {status}")
    



