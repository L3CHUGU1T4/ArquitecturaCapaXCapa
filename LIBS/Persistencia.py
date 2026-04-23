"""
Capa de persistencia: el API de IA recibe metadata de negocio + esquema real de MySQL y devuelve SQL.
"""

from __future__ import annotations

import json
import os
import re
from typing import Any

from LIBS.BaseDatos import describir_esquema_mysql


def _requerir_api_key() -> None:
    if not (os.environ.get("OPENAI_API_KEY") or "").strip():
        raise RuntimeError(
            "Persistencia requiere el API de OpenAI. Define la variable de entorno OPENAI_API_KEY."
        )


def _extraer_sql(texto: str) -> str:
    fence = re.search(r"```(?:sql)?\s*([\s\S]*?)```", texto, re.IGNORECASE)
    if fence:
        texto = fence.group(1).strip()
    m = re.search(r"\bselect\b[\s\S]+", texto, re.IGNORECASE)
    if not m:
        raise ValueError("El modelo no devolvió una sentencia SELECT válida.")
    return m.group(0).strip().rstrip("`").strip()


def ejecutar_persistencia(
    payload_negocios: dict[str, Any],
    cfg_mysql: dict[str, Any],
) -> dict[str, Any]:
    """
    Genera SQL con OpenAI usando el esquema introspectado de tu base MySQL.
    """
    if payload_negocios.get("capa") != "negocios":
        raise ValueError("La entrada de persistencia debe ser la salida de la capa negocios.")

    _requerir_api_key()

    esquema = describir_esquema_mysql(cfg_mysql)
    pregunta_id = payload_negocios.get("pregunta_id")
    meta = payload_negocios.get("meta", {})
    sql = _generar_sql_openai(pregunta_id, meta, payload_negocios, esquema)

    return {
        "capa": "persistencia",
        "pregunta_id": pregunta_id,
        "sql": sql.strip(),
        "modo_generacion": "openai",
        "meta_negocio": meta,
        "esquema_introspeccion": esquema,
    }


def _generar_sql_openai(
    pregunta_id: Any,
    meta: dict[str, Any],
    payload_negocios: dict[str, Any],
    esquema_doc: str,
) -> str:
    from openai import OpenAI

    client = OpenAI()
    modelo = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
    user_blob = {
        "pregunta_id": pregunta_id,
        "pregunta_texto": payload_negocios.get("pregunta_texto"),
        "meta_negocio": meta,
    }

    completion = client.chat.completions.create(
        model=modelo,
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": (
                    "Eres un generador de SQL para MySQL (dialecto MySQL 8+). "
                    "Usa exclusivamente tablas y columnas del siguiente esquema real:\n\n"
                    + esquema_doc
                    + "\n\nDevuelve únicamente una sentencia SELECT, sin comentarios ni markdown."
                ),
            },
            {
                "role": "user",
                "content": json.dumps(user_blob, ensure_ascii=False),
            },
        ],
    )
    texto = completion.choices[0].message.content or ""
    return _extraer_sql(texto)


def ejecutar_persistencia_desde_json(texto: str, cfg_mysql: dict[str, Any]) -> dict[str, Any]:
    data = json.loads(texto)
    return ejecutar_persistencia(data, cfg_mysql)
