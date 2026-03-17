'''
Frequency Analyzer
Counts the frequency of words in a paragraph and reports the frequency of
 the five most frequent words. Paragraph is based on user input.
'''
import string as str

print("Paste a paragraph into the next line: ")
text = input()

for char in str.punctuation:
    text = text.replace(char, "")
words = text.split()

frequency = {}
for word in words:
    if word not in frequency:
        frequency[word] = 1
    else:
        frequency[word] += 1

frequency_sorted = sorted(frequency.items() , key=lambda x:x[1], reverse=True)
print()
print(frequency_sorted)

print()
print("Most frequent words are: ")
print("----------------------------")

for rank in range (5):
    word = frequency_sorted[rank]
    print(f"  {rank + 1}. {word[0]}: {word[1]}")