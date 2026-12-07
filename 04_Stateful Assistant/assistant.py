# assistant.py
# ---------------------------------------------------------------
# GOAL: A chatbot that REMEMBERS the conversation.
# The model itself has no memory, so we keep a list of messages
# (the "notebook") and send the WHOLE list every time.
# ---------------------------------------------------------------

# "typing" helps us write type hints (labels that tell readers
# what kind of data a variable holds). Python does NOT enforce them.
from typing import List, Dict

# Client        -> the object that talks to the Ollama server
# ResponseError -> the error Ollama raises when something goes wrong
#                  (e.g. model not found)
from ollama import Client, ResponseError

# Settings from our own config.py file, so we change them in ONE place
from config import MODEL_NAME, OLLAMA_HOST, DEFAULT_SYSTEM_PROMPT, DEFAULT_TEMPERATURE


# A CLASS = a box that keeps DATA (history, client) and the
# FUNCTIONS that work on that data (add_message, chat_stream) together.
# "Stateful" = it remembers things (its state).
class StatefulAssistant:

    # __init__ runs AUTOMATICALLY once, when we write StatefulAssistant().
    # It is the "setup" step.
    # "self" = this particular chatbot object.
    # system_prompt has a default value, so we can create a bot with
    # StatefulAssistant() or StatefulAssistant("You are a pirate").
    def __init__(self, system_prompt: str = DEFAULT_SYSTEM_PROMPT):

        # Create the connection to Ollama ONCE and store it on self,
        # so every method of this bot can reuse it later.
        self.client = Client(host=OLLAMA_HOST)

        # Save the system prompt (the rulebook) on the object
        self.system_prompt = system_prompt

        # The notebook: a list of dictionaries, starting empty.
        # (The part after ":" is just a type hint.)
        self.history: List[Dict[str, str]] = []

        # Fill the notebook with the first message (the system prompt)
        self._initialize_memory()

    # Leading underscore = "internal helper, don't call from outside".
    # It resets the notebook to ONLY the system message.
    # We use it in two places: at startup and when the user clears memory.
    def _initialize_memory(self) -> None:
        self.history = [{"role": "system", "content": self.system_prompt}]

    # Adds ONE message to the end of the notebook.
    # role    -> who said it: "user" or "assistant" (or "system")
    # content -> the actual text
    # Having one function for this means the message format
    # is written in only one place.
    def add_message(self, role: str, content: str) -> None:
        self.history.append({"role": role, "content": content})

    # Forget the conversation: go back to the starting state
    def clean_memory(self) -> None:
        self._initialize_memory()

    # Show everything stored in memory (useful for learning/debugging).
    # enumerate gives us the index (i) and the message (msg) together.
    def inspect_memory(self) -> None:
        for i, msg in enumerate(self.history):
            print(i, msg["role"], ":", msg["content"])

    # THE MAIN FUNCTION: one full round of conversation
    def chat_stream(self, user_input: str) -> None:

        # STEP 1: put the user's message in the notebook
        self.add_message("user", user_input)

        # An empty string. As the reply arrives piece by piece,
        # we join the pieces here to rebuild the full answer.
        response = ""

        # try/except: if something fails (Ollama not running, etc.)
        # the program should not crash.
        try:
            # STEP 2: send the WHOLE notebook to the model.
            # model    -> which model to use
            # messages -> the full history (the context window)
            # stream   -> True = get the reply in small pieces as it is
            #             generated (text appears word by word)
            # options  -> model settings, e.g. temperature (creativity)
            stream = self.client.chat(
                model=MODEL_NAME,
                messages=self.history,
                stream=True,
                options={"temperature": DEFAULT_TEMPERATURE},
            )

            # end="" means: don't jump to a new line after printing
            print("AI: ", end="")

            # STEP 3: with stream=True we don't get one answer,
            # we get many small chunks, so we loop over them.
            for chunk in stream:
                # Each chunk is a dictionary (parsed JSON).
                # The small piece of text lives at chunk["message"]["content"]
                token = chunk["message"]["content"]

                # Print it immediately (flush=True shows it right away)
                print(token, end="", flush=True)

                # Also add it to our full reply
                response += token

            print("\n")  # blank line after the reply ends

            # STEP 4: save the model's full reply in the notebook as an
            # "assistant" message. THIS is what creates memory: next time,
            # the model will see its own previous answer too.
            self.add_message("assistant", response)

        # ResponseError is more specific, so it goes FIRST
        except ResponseError as e:
            print("Model error:", e)
            # Remove the user message we added in Step 1 (.pop() removes
            # the last item), so history has no question without an answer.
            self.history.pop()

        # Any other unexpected error
        except Exception as e:
            print("Unexpected error:", e)
            self.history.pop()