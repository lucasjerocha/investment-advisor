from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()


DEFAULT_MODEL = "gpt-5.4-mini"


def _render_prompt(prompt, placeholders):
    rendered = prompt
    for key, value in placeholders.items():
        rendered = rendered.replace("{" + key + "}", str(value))
    return rendered


def chat_completion(system_prompt, user_prompt, model=DEFAULT_MODEL, **placeholders):
    """Executa uma chamada reutilizável ao chat.completions com templates."""
    messages = []

    if system_prompt:
        messages.append(
            {
                "role": "system",
                "content": _render_prompt(system_prompt, placeholders),
            }
        )

    messages.append(
        {
            "role": "user",
            "content": _render_prompt(user_prompt, placeholders),
        }
    )

    response = client.chat.completions.create(
        model=model,
        messages=messages,
    )
    return response.choices[0].message.content.strip()


def chat_completion_structured(
    system_prompt,
    user_prompt,
    schema_name,
    json_schema,
    model=DEFAULT_MODEL,
    **placeholders,
):
    messages = []

    if system_prompt:
        messages.append(
            {
                "role": "system",
                "content": _render_prompt(system_prompt, placeholders),
            }
        )

    messages.append(
        {
            "role": "user",
            "content": _render_prompt(user_prompt, placeholders),
        }
    )

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": schema_name,
                "schema": json_schema,
                "strict": True,
            },
        },
    )
    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    system_prompt = "Você é um assistente útil para {area}."
    user_prompt = "Explique {tema} de forma simples."
    area = "análise de dados"
    tema = "regressão linear"

    result = chat_completion(system_prompt, user_prompt, area=area, tema=tema)
    print(result)
