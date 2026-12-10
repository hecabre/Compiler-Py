from tokens import TOKENS, KEYWORDS

def tokenize(code: str) -> list:
    tokens = []
    i = 0
    instructions = code.split(" ")
    out = []
    for instruction in range(len(instructions)):
        if instructions[instruction] in TOKENS:
            tokens.append(TOKENS[instructions[instruction]])
        if instruction != 0 and instructions[instruction - 1] == "v":
            tokens.append(("IDENTIFIER", instructions[instruction - 1]))

    return tokens

print(tokenize("v HOLA"))
