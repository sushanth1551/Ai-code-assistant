from agents.security_agent import SecurityAgent

agent = SecurityAgent()

code = """
password = "1234"
query = "SELECT * FROM users WHERE id = " + user_input
eval("print('hack')")
"""

print(agent.analyze(code))
