from app.services.llm_service import generate_llm_text

try:
    result = generate_llm_text(
        system_prompt="You are a helpful assistant.",
        user_prompt="Say hello in one short sentence."
    )
    print(result)
except Exception as exc:
    print(str(exc))