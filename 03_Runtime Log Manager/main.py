import json
from datetime import datetime
from pathlib import Path
folder=Path("data")
folder.mkdir(exist_ok=True)

def config()->None:    
    default_config = {
    "model": "llama3.2",
    "temperature": 0.7,
  }

    config_path=folder/"config.json"

    try:
        with open(config_path, "r") as f:
            print("File already exists!!")
    except FileNotFoundError:
        with open(config_path,"w") as f:
            json.dump(default_config, f, indent=4)
            print("File created and default configuration has beed added!!!")

session=[]
def runtime_log()->list:
    log={}
    log["timestamp"]=datetime.now().isoformat()
    log["status"]=input("Enter the status ")
    log["prompt"]=input("Enter your question!!")
    log["duration"]=input("Enter the duration in seconds: ")

    session.append(log)
    return session


def execution()->None:
    execution_path=folder/"execution_logs.json"

    try:
        with open(execution_path, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        with open(execution_path, "w") as f:
            json.dump(runtime_log(), f, indent=4)

config()
execution()




    








