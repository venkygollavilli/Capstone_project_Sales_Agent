import os
import sys

# Add project root to PYTHONPATH
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(ROOT_DIR)

from src.agent.agent_runner import handle_user_input

def main():
    print("Sales Agent Ready")
    while True:
        user = input("You: ")
        if user.lower() == "exit":
            break
        print("Agent:", handle_user_input(user))

if __name__ == "__main__":
    main()
