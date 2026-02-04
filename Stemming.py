from nltk.stem import PorterStemmer

ps = PorterStemmer()

sentence = "Running runners run and easily ran towards the finishing line"


words = sentence.split()

print("Word\t\tStem")
for word in words:
    print(word, "\t\t", ps.stem(word))