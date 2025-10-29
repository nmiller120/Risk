

from Prompter import Prompter

prompter = Prompter()
prompter.printIntro()
while not prompter.getGameState().isExited():
    userInput = input("Risk> ")
    prompter.handleInput(userInput)


















