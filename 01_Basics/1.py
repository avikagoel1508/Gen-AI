import sys
from ollama import Client 
from config import MODEL_NAME, DEFAULT_SYSTEM_PROMPT

def run_single_query(user_prompt:str)->None:
    try:
        client=Client() #direactly calls local host port 11434   client connects direclty with ollama wala part
        print("sending req to model")
        response=client.generate(
            model=MODEL_NAME,
            prompt=user_prompt,
            system=DEFAULT_SYSTEM_PROMPT,
            options={
              "temperature":0.7
            }
        )
        print("AI response")
        print(response)
    except Exception as e:
        print("error")

if __name__=="__main__":
    test_prompt="Why sky is blue?"
    run_single_query(test_prompt)
