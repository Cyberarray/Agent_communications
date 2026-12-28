import re
def tokenize(code):
    tokens = re.findall(r'[a-z]+|[0-9]+|:=|\+|\-|\*|\/|\(|\)', code)
    return tokens
