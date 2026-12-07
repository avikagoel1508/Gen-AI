import sys
from ollama import Client,ResponseError
from typing import List, Dict
from config import MODEL_NAME, OLLAMA_HOST, DEFAULT_SYSTEM_PROMPT, DEFAULT_TEMPERATURE

class buddy:
    def __init__(self, system_prompt:str=DEFAULT_SYSTEM_PROMPT):
        self.client=Client(host=OLLAMA_HOST)
        self.system_prompt=system_prompt
        self.history:List[Dict[str, str]]=[]
        self.score=0
        self.topic=input("Enetr the topic u want to study ")
        self._initialize_memory()

    def _initialize_memory(self)->None:
        self.history=[{"role":"system", "content":f"{self.system_prompt} the topic is {self.topic}."}]    

    def add_msg(self, role:str, content:str)->None:
        self.history.append({"role":role, "content":content})    

    def clean_memory(self)->None:
        self._initialize_memory()

    def chat_stream(self, user_input:str)->None:
        self.add_msg("user", user_input)
        response=""
        try:
#stream=False = the model writes the whole answer, then sends it as one parcel. You wait, then get everything.
#stream=True = the model sends the answer word by word as it's being written, like someone typing live to you.
            stream=self.client.chat(
                model=MODEL_NAME,
                messages=self.history,
                options={"temperature":DEFAULT_TEMPERATURE},
                stream=True,
            )    

            print("Now its AI's turn!!")

            for chunk in stream:
                token=stream['message']['content']
                print(token)
                response+=token
            self.add_msg("assistant", response)
        except ResponseError as e:
            print("Model error", e)
            self.history.pop()
        except Exception as e:
            print("Unexpected Error", e)   
            self.history.pop()     

    def inspect_memory(self)->None:
        for i, msg in enumerate(self.history):
            print(i, msg["role"], ":", msg["content"])            