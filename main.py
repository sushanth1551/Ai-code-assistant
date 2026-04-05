from agents.test_agent import run_test_agent

if __name__ == "__main__":
    code = input("Enter code:\n")
    result = run_test_agent(code)
    print(result)