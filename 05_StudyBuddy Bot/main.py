import sys
from assistant import buddy

def main():
    assistant=buddy()
    print(assistant.history)
    user_input=input("enter the topic u want quiz on")

if __name__=="__main__":
    main()