# RollNumber_Lab1_T2.py

text = """
Artificial Intelligence is the simulation of human intelligence processes by machines, especially computer systems. 
These processes include learning, reasoning, and self-correction. AI is becoming a core part of modern technology 
and is being used in various fields like healthcare, finance, and transportation. Students at FAST NUCES are 
learning Python to build these AI systems because Python offers freedom and simplicity compared to C++. 
The journey from a C++ warrior to an AI builder is challenging but rewarding. Understanding data structures 
and algorithms is essential for any programmer. Let's embrace the power of Python and build the future 
of technology together in this lab.
"""


sentences = text.count('.') + text.count('!') + text.count('?') # sentences ends with . ! ? so their count will give count of snetences

clean_text = text.lower().replace('.', '').replace(',', '').replace('\n', ' ') # convert to lower and replace unecessary punctuations

words = clean_text.split() #to make the text in a form of list of words

total_words = len(words)

unique_words = set(words) # set removes dupliates



stop_words = {'the', 'a', 'an', 'is', 'in', 'to', 'and', 'of', 'for', 'it', 'on', 'that', 'with', 'was'}

freq_dict = {}

# loop through list of words

for w in words:
    if w not in stop_words and w.strip(): # if not in stop words
    
        freq_dict[w] = freq_dict.get(w, 0) + 1   # add to dict and increment 1 to the value if not so add 1 to0 

sorted_freq = sorted(freq_dict.items(), key=lambda x: x[1], reverse=True)[:10] # top 10 most frequent words in descneding order


longest = max(unique_words, key=len) # find max based on len of  words
shortest = min(unique_words, key=len)
avg_len = sum(len(w) for w in words) / total_words

print("--- Text Analysis Report ---")
print(f"Total Words: {total_words}")
print(f"Sentences: {sentences}")
print(f"Unique Words: {len(unique_words)}")
print(f"Longest Word: {longest}")
print(f"Shortest Word: {shortest}")
print(f"Avg Word Length: {avg_len:.2f}")

print("\n--- Top 10 Word Frequencies ---")
for word, count in sorted_freq:
    chart = "#" * count
    print(f"{word:<15} | {chart} ({count})")