from janome.tokenizer import Tokenizer

text = "美しいこの星で今日もPythonの勉強をしている"
tokenizer = Tokenizer()

for token in tokenizer.tokenize(text):
    print(token)

