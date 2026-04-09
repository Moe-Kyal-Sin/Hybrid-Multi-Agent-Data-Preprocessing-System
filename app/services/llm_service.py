import json

from google import genai

from app.config import GEMINI_API_KEY, GEMINI_MODEL_NAME, LLM_ENABLED


class LLMServiceError(Exception):
    pass


def generate_llm_text(
    system_prompt: str,
    user_prompt: str,
    temperature: float = 0.2,
) -> str:
    if not LLM_ENABLED:
        raise LLMServiceError("LLM is not enabled. Missing GEMINI_API_KEY.")

    try:
        client = genai.Client(api_key=GEMINI_API_KEY)

        response = client.models.generate_content(
            model=GEMINI_MODEL_NAME,
            contents=f"{system_prompt}\n\n{user_prompt}",
            config={
                "temperature": temperature,
            },
        )

        text = (response.text or "").strip()

        if not text:
            raise LLMServiceError("Gemini returned an empty response.")

        return text

    except Exception as exc:
        raise LLMServiceError(f"Gemini request failed: {str(exc)}") from exc


def generate_llm_json(
    system_prompt: str,
    user_prompt: str,
    temperature: float = 0.1,
) -> dict:
    if not LLM_ENABLED:
        raise LLMServiceError("LLM is not enabled. Missing GEMINI_API_KEY.")

    try:
        client = genai.Client(api_key=GEMINI_API_KEY)

        response = client.models.generate_content(
            model=GEMINI_MODEL_NAME,
            contents=f"{system_prompt}\n\n{user_prompt}",
            config={
                "temperature": temperature,
                "response_mime_type": "application/json",
            },
        )

        text = (response.text or "").strip()

        if not text:
            raise LLMServiceError("Gemini returned an empty JSON response.")

        return json.loads(text)

    except Exception as exc:
        raise LLMServiceError(f"Gemini JSON request failed: {str(exc)}") from exc