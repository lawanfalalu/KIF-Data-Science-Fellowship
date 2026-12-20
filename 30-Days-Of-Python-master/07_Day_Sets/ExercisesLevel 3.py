# 1. Compare the list and set lengths
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
ages_set = set(ages)

print(len(ages), len(ages_set))  # 10, 6
# The list is longer because the set keeps only unique values.

# 3. Count unique words
sentence = 'I am a teacher and I love to inspire and teach people.'
unique_words = set(sentence.split())
print(len(unique_words))  # 10
