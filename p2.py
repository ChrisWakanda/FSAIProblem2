from random import random, choice

#Global variable definitions
colors = ['A', 'B', 'C', 'D', 'E', 'F']
permutations = [] #all possible permutations of the colors w/o repetition.
minimum=float('inf') #maximim number of guesses taken over 360 games.
maximum=float('-inf') #minimum number of guesses taken over 360 games.
average=0 #average number of guesses taken over 360 games.
total=0 #total number of guesses taken over 360 games, used to calculate average.

#generating all possible permutations of the colors w/o repetition using a simple backtracking approach.
def backtrack(current):
    if len(current)==4:
        permutations.append(current)
        return
    for color in colors:
        if color not in current:
            backtrack(current+color)
backtrack("")

S=permutations.copy()

def feedback(guess, code): #function to calculate feedback (red and white pegs) for each guess compared to the actual inptted hidden code.
    red=0
    white=0
    mpp={} #storing the index of each color of the code in a hashmap for quick lookup.
    for index, color in enumerate(code):
        mpp[color]=index
    for i, g in enumerate(guess):
        if g in mpp and mpp[g]==i:
            red+=1
        elif g in mpp and mpp[g]!=i:
            white+=1
    return red, white

def agent(guess, r, w): # #agent to guess the code based on the feedback received. 
    global S
    newS=[]
    for perm in S:
        gred, gwhite = feedback(guess, perm)
        if gred==r and gwhite==w:
            newS.append(perm)
    S=newS
    randomguess=choice(S)
    return randomguess

def analytics(numOfGuesses): # Analytics Hub for calcualting the minimum, maximum, average number of guesses taken over 360 games. Used in the mastermind function.
    global minimum, maximum, average, total
    if numOfGuesses > maximum:
        maximum=numOfGuesses
    if numOfGuesses < minimum:
        minimum=numOfGuesses
    total+=numOfGuesses
    average=total/len(permutations)

def Mastermind(code): #Main function to run the mastermind games.
    global S
    S = permutations.copy()
    guessNumber=0
    red=0
    white=0
    mpp={} #storing the index of each color of the code in a hashmap for quick lookup.
    guess=choice(S)
    for index, color in enumerate(code):
        mpp[color]=index
    
    while red!=4:
        guessNumber+=1
        red, white = feedback(guess, code)
        if red==4:
            print(f"Congratulations! You've guessed the code in {guessNumber} guesses.")
            analytics(guessNumber)
            break
        print(f"Guess: {guess}, Red: {red}, White: {white}, Guess Number: {guessNumber}")
        guess=agent(guess, red, white)
        red=0
        white=0

def all_possible_codes(): #Function to run the mastermind game for all possible codes.
    for perm in permutations:
        Mastermind(perm)
    print("")
    print("Analytics for 360 games:")
    print(f"Minimum guesses: {minimum}, Maximum guesses: {maximum}, Average guesses: {average}")

all_possible_codes()

                