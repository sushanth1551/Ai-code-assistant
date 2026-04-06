class SecurityAgent:
    def load_prompt():
      with open("prompts/security.prompt.md", "r") as f:
    SECURITY_PROMPT = f.read()
    
    def __init__(self):
        pass

    def analyze(self, code):
     prompt = f"{SECURITY_PROMPT}\n\nCode:\n{code}"

    
    issues = []

    if "password" in code.lower():
        issues.append({
            "type": "Hardcoded Password",
            "severity": "HIGH",
            "fix": "Use environment variables"
        })

    if "SELECT" in code.upper() and "+" in code:
        issues.append({
            "type": "SQL Injection",
            "severity": "HIGH",
            "fix": "Use parameterized queries"
        })

    if "eval(" in code:
        issues.append({
            "type": "Use of eval()",
            "severity": "HIGH",
            "fix": "Avoid eval()"
        })

    return {
        "agent": "SecurityAgent",
        "issues": issues,
        "note": "Prompt integrated (AI coming next)"
    }