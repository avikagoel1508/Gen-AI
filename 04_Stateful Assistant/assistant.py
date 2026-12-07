import sys
from typing import List,Dict
from ollama import Client, ResponseError
from config import MODEL_NAME, OLLAMA_HOST, DEFAULT_SYSTEM_PROMPT, DEFAULT_TEMPERATURE
class StatefullAssistant:
    def __init__(self, system_prompt:str=DEFAULT_SYSTEM_PROMPT):
        self.client=Client(host=OLLAMA_HOST)
        self.system_prompt=system_prompt
        self.history:List[Dict[str, str]]=[]
        self._initialize_memory()

    def _initialize_memory(self)->None:
        """Set up initial system instructions"""
        self.history=[{
            "role":"system","content":self.system_prompt
            }]
    def add_message(self,role:str, content:str)->None:
        self.history.append({"role":role, "content":content})

    def clean_memory(self)->None:
        self._initialize_memory()

    def inspect_memory(self)->None:
        """Total and exact stuff stored in memory"""
        for i, msg in enumerate(self.history):
            print(i, msg["role"], ":", msg["content"])

    def chat_stream(self, user_input:str):
        self.add_message("user", user_input)
        response=""
        try:
            stream=self.client.chat(
                model=MODEL_NAME,
                messages=self.history,
                stream=True,  #it is an optimization
                options={"temperature":DEFAULT_TEMPERATURE}
            )
            
            for chunks in stream:
                token=chunks['message']['content']
                print(token,end='')
                response+=token
            print('\n')
            self.add_message("assistant", response)

        except ResponseError as e:
            self.history.pop() #rollback to last input of user in case of failure
            print(e)
        except Exception as e:
            self.history.pop()




