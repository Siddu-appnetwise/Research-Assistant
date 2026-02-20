from agent import run_agent

if __name__ == "__main__":
    user_input = input("Enter your goal: ")
    result = run_agent(user_input)
    print("\nAgent Output:\n")
    print(result)
