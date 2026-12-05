import json
from datetime import datetime

def load_session()->list:
   try:
      with open("sessions.json", "r") as f:
         return json.load(f)
   except FileNotFoundError:
      return[]  
   
def take_input(sessions:list)->None:
 
 while True:
    data={}
    print("Enter your name")
    name=input()
    print("Ask your Question")
    question=input()
    data["name"]=name
    data["question"]=question
    data["createdAt"]=datetime.now().isoformat()
    sessions.append(data)
    user_input=input("Type exit to stop!!")
    if(user_input=="exit"):
        print(sessions)
        break

sessions=load_session()
take_input(sessions)       

with open("sessions.json", "w") as f:
   json.dump(sessions, f, indent=4)
