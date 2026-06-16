test_dict = {'Codingal': 3, 'is': 2, 'best': 2, 'for': 2, 'Coding': 1}

print("Test Dictionary:", test_dict)

word = input("Enter the value to check frequency: ")

if word in test_dict:
    print("Frequency of", word, "=", test_dict[word])
else:
    print(word, "not found in the dictionary")