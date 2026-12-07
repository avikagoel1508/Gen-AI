import sys
from assistant import StatefullAssistant

def main():
    assistant=StatefullAssistant()
    print("Type 'clear' to reset, 'memory' to inspect, 'exit' to quit.")
    while True:
        try:
            user_input=input().strip()
            if not user_input:
                continue
            if user_input.lower()=="exit":
                break
            if user_input.lower()=="clear":
                assistant.clean_memory()
                print("Memory cleared")
                continue
                #inspect memory
            if user_input.lower()=="memory":
                assistant.inspect_memory()
                continue    
            
            assistant.chat_stream(user_input)
        except KeyboardInterrupt:
            print("byebye")
            break
if __name__=="__main__":
    main()
