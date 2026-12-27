import math
import random

singleChars = {}
doubleChars = {}

#get the five most likely subsequent chars given one char
def subsequent_char(c):
    maxOccurDict = {}
    for key in doubleChars:
        if (key[0] == c):
            maxOccurDict[key] = doubleChars[key]

    maxOccurList = sorted(maxOccurDict.items(), reverse=True, key=lambda item: item[1])
    return maxOccurList[:5]

#get the probability distribution of likely subsequent chars given one char
def probs_after(c):
    count = 0
    probDict = {}
    for key in doubleChars:
        if (key[0] == c):
            count = count + doubleChars[key]
            probDict[key[1]] = doubleChars[key]
    
    #calculated by individual next char occurence / total occurence of all possible next char
    for key in probDict:
        probDict[key] = probDict[key] / count
        
    return probDict

#repeatedly take a random (weighted) selection from probs_after for each new char
def generate(start, length):
    curr = start
    generatedText = ""
    for x in range(length):
        probDict = probs_after(curr)
        resList = random.choices(list(probDict.keys()), weights = probDict.values())
        generatedText = generatedText + resList[0]
        curr = generatedText[-1]

    return start + generatedText   

def loss():
    probDict = {}
    total = 0
    countPairs = 0

    #creating a new dictionary where each char has its own probability distribution
    for c in singleChars:
        probDict[c] = probs_after(c)
    
    #go through each pair (unique)
    for dc in doubleChars:
        #keep a running total where you log(model's probability of xy) if y followed x in the actual text
        #multiply by all occurences of the unique double pairs (alternatively, loop through all pairs)
        #add since you are logging, so multiplication turns to division
        total = total + ((math.log(probDict[dc[0]][dc[1]])) * doubleChars[dc])

        countPairs = countPairs + doubleChars[dc]
    
    #loss is an average, so the -log(pairs) divided by the amount of pairs
    return (total * -1) / countPairs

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

#getting the total unique characters
totalUC = 0
for char in singleChars:
    #print(char)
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

#text generated of length 300 starting at a new line
print(generate('\n', 300))

print(loss())