import random

singleChars = {}
doubleChars = {}

def subsequent_char(c):
    maxOccurDict = {}
    for key in doubleChars:
        if (key[0] == c):
            maxOccurDict[key] = doubleChars[key]

    maxOccurList = sorted(maxOccurDict.items(), reverse=True, key=lambda item: item[1])
    return maxOccurList[:5]

def probs_after(c):
    count = 0
    probDict = {}
    for key in doubleChars:
        if (key[0] == c):
            count = count + doubleChars[key]
            probDict[key[1]] = doubleChars[key]
    
    for key in probDict:
        probDict[key] = probDict[key] / count
        
    return probDict

def generate(start, length):
    curr = start
    generatedText = ""
    for x in range(length):
        probDict = probs_after(curr)
        resList = random.choices(list(probDict.keys()), weights = probDict.values())
        generatedText = generatedText + resList[0]
        curr = generatedText[-1]

    return start + generatedText   

with open("input.txt", "r", encoding="utf-8") as file:
    text = file.read()
    
    #counting the characters
    for pos in range(len(text)):
        if text[pos] not in singleChars:
            singleChars[text[pos]] = 1
        else:
            singleChars[text[pos]] = singleChars[text[pos]] + 1
    
    #counting the character pairs
    for pos in range(len(text) - 1):
        if ((text[pos] + text[pos + 1]) not in doubleChars):
            doubleChars[text[pos] + text[pos + 1]] = 1
        else:
            doubleChars[text[pos] + text[pos + 1]] = doubleChars[text[pos] + text[pos + 1]] + 1

totalUC = 0
for char in singleChars:
    print(char)
    totalUC = totalUC + 1

#total characters
print(len(text))
#total unique characters
print(totalUC)
#most common subsequent letters of 'q'
print(subsequent_char('q'))
#most common subsequent letters of ' ' (a space)
print(subsequent_char(' '))
#and the same in a probability distribution
print(probs_after('q'))
print(sum(probs_after(' ').values()))

print(generate('\n', 300))