from jiwer import wer, cer

reference = "Hello world"
prediction = "helo wrld"

word_error = wer(reference, prediction)
char_error = cer(reference, prediction)


# measure = compute_measure(reference, prediction)

print(f"Word Error Rate (WER): {word_error:.2f}")
print(f"Character Error Rate (CER): {char_error:.2f}")
# print("Detailed Measures:", measure)