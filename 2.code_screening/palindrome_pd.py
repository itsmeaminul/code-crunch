import os
import glob
import pandas as pd


# check palindrome function
# maD.am
def is_palindrome(s):
    # nomalize input string
    normalize_s = ''.join(char.lower() for char in s if char.isalnum())
    return normalize_s == normalize_s [::-1]

# Test is palindrome function
# print(is_palindrome("maD.am"))

if __name__ == "__main__":
    INPUT_DIR = "input"
    OUTPUT_DIR = "output"
    OUPUT_FILE_NAME = "output1.csv"
    merged_saved_file_path = os.path.join(OUTPUT_DIR, OUPUT_FILE_NAME)

    all_dfs = []
    
    for file_path in glob.glob(os.path.join(INPUT_DIR, '*.csv')):
        # read csv file
        csv_df = pd.read_csv(file_path)
        
        csv_df['is_palindrome'] = csv_df['text'].apply(is_palindrome)
        all_dfs.append(csv_df)

    # merge all datafrmae if multiple files
    output_df = pd.concat(all_dfs, ignore_index=True)

    # Save to CSV
    output_df.to_csv(merged_saved_file_path, sep=',', index=False)
    

