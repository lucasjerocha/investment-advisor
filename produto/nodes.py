import json

from openai_chat_completions import chat_completion
from openai_chat_completions import chat_completion_structured

from produto.prompts import (
    SYSTEM_PROMPT_CLASSIFIER,
    SYSTEM_PROMPT_MACRO,
    SYSTEM_PROMPT_CRYPTOS,
    SYSTEM_PROMPT_INTERNACIONAL,
    SYSTEM_PROMPT_PADRONIZACAO_LOTE,
    SYSTEM_PROMPT_RENDA_FIXA,
    SYSTEM_PROMPT_RENDA_VARIAVEL,
    USER_PROMPT_PADRONIZACAO_LOTE,
    USER_PROMPT_ATIVO,
    USER_PROMPT_CLASSIFIER,
    USER_PROMPT_MACRO,
)


def _parse_json_or_raw(response, fallback):
    try:
        return json.loads(response)
    except json.JSONDecodeError:
        return fallback


PRESSURE_SCHEMA = {
    "type": "object",
    "properties": {
        "classe": {"type": "string"},
        "subtipo": {"type": "string"},
        "ativo": {"type": ["string", "null"]},
        "direcao": {"type": "string"},
        "forca": {"type": "number"},
        "drivers": {"type": "array", "items": {"type": "string"}},
        "trace": {
            "type": "object",
            "properties": {
                "resumo": {"type": "string"},
                "tipo": {"type": "string"},
                "noticias": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["resumo", "tipo", "noticias"],
            "additionalProperties": False,
        },
    },
    "required": ["classe", "subtipo", "ativo", "direcao", "forca", "drivers", "trace"],
    "additionalProperties": False,
}


def macro_analysis(state):
    response = chat_completion(
        SYSTEM_PROMPT_MACRO,
        USER_PROMPT_MACRO,
        news_text=state["news_text"],
    )
    return {"macro_analysis": _parse_json_or_raw(response, response)}


def classify_asset_class(state):
    response = chat_completion(
        SYSTEM_PROMPT_CLASSIFIER,
        USER_PROMPT_CLASSIFIER,
        macro_analysis=state["macro_analysis"],
    )
    parsed = _parse_json_or_raw(response, {})
    asset_classes = []
    if isinstance(parsed, dict):
        for key in ["renda_variavel", "renda_fixa", "cripto", "internacional"]:
            if parsed.get(key):
                asset_classes.append(
                    {
                        "renda_variavel": "Renda Variável",
                        "renda_fixa": "Renda Fixa",
                        "cripto": "Criptos",
                        "internacional": "Internacional",
                    }[key]
                )
    return {"asset_classes": asset_classes}


def renda_fixa_analysis(state):
    response = chat_completion_structured(
        SYSTEM_PROMPT_RENDA_FIXA,
        USER_PROMPT_ATIVO,
        "renda_fixa_pressure",
        PRESSURE_SCHEMA,
        asset_class="Renda Fixa",
        news_text=state["news_text"],
        macro_analysis=state["macro_analysis"],
    )
    return {
        "renda_fixa_analysis": _parse_json_or_raw(response, {}),
        "completed_asset_classes": ["Renda Fixa"],
    }


def _merge_completed(state, asset_class):
    completed = set(state.get("completed_asset_classes", []))
    completed.add(asset_class)
    return sorted(completed)


def renda_variavel_analysis(state):
    response = chat_completion_structured(
        SYSTEM_PROMPT_RENDA_VARIAVEL,
        USER_PROMPT_ATIVO,
        "renda_variavel_pressure",
        PRESSURE_SCHEMA,
        asset_class="Renda Variável",
        news_text=state["news_text"],
        macro_analysis=state["macro_analysis"],
    )
    return {
        "renda_variavel_analysis": _parse_json_or_raw(response, {}),
        "completed_asset_classes": _merge_completed(state, "Renda Variável"),
    }


def criptos_analysis(state):
    response = chat_completion_structured(
        SYSTEM_PROMPT_CRYPTOS,
        USER_PROMPT_ATIVO,
        "cripto_pressure",
        PRESSURE_SCHEMA,
        asset_class="Criptos",
        news_text=state["news_text"],
        macro_analysis=state["macro_analysis"],
    )
    return {
        "criptos_analysis": _parse_json_or_raw(response, {}),
        "completed_asset_classes": _merge_completed(state, "Criptos"),
    }


def internacional_analysis(state):
    response = chat_completion_structured(
        SYSTEM_PROMPT_INTERNACIONAL,
        USER_PROMPT_ATIVO,
        "internacional_pressure",
        PRESSURE_SCHEMA,
        asset_class="Internacional",
        news_text=state["news_text"],
        macro_analysis=state["macro_analysis"],
    )
    return {
        "internacional_analysis": _parse_json_or_raw(response, {}),
        "completed_asset_classes": _merge_completed(state, "Internacional"),
    }


def padronizacao_noticia(state):
    expected = set(state.get("asset_classes", []))
    completed = set(state.get("completed_asset_classes", []))
    if expected and completed != expected:
        return {}
    specialized_analyses = {
        key: value
        for key, value in state.items()
        if key.endswith("_analysis") and key not in {"macro_analysis"}
    }
    return {
        "news_text": state["news_text"],
        "macro_analysis": state["macro_analysis"],
        "asset_classes": state.get("asset_classes", []),
        "specialized_analyses": specialized_analyses,
    }


def padronizacao_lote(news_items):
    pressures = []
    for item in news_items:
        for pressure in item.get("pressures", []):
            pressures.append(pressure)
    return {"pressures": pressures}


def route_assets(state):
    asset_classes = state.get("asset_classes", [])
    routes = []
    if "Renda Fixa" in asset_classes:
        routes.append("renda_fixa_analysis")
    if "Renda Variável" in asset_classes:
        routes.append("renda_variavel_analysis")
    if "Criptos" in asset_classes:
        routes.append("criptos_analysis")
    if "Internacional" in asset_classes:
        routes.append("internacional_analysis")
    return routes or ["renda_variavel_analysis"]
