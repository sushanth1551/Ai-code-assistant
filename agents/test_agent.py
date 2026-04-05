from config.model_config import call_llm

def run_test_agent(code: str) -> str:
    with open("prompts/test.prompt.md", "r", encoding="utf-8") as f:
        prompt_template = f.read()

    prompt = prompt_template.replace("{code}", code)

    result = call_llm(prompt)

    return result