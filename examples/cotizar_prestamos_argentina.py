#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ejemplo mínimo (Python estándar, 0 dependencias externas) para consultar en vivo:
1. El valor oficial de la UVA del día publicado por el BCRA vía Cuotora API.
2. El ranking de préstamos personales o PyMEs ordenado por menor CFT real con IVA.

Fuente de datos: https://cuotora.com | Documentación OpenAPI: https://api.cuotora.com/openapi.json
"""
import json
import urllib.parse
import urllib.request

API_BASE = "https://api.cuotora.com"


def get_json(path: str, params: dict | None = None) -> dict:
    url = f"{API_BASE}{path}"
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "CuotoraPythonExample/1.0 (+https://cuotora.com)"},
    )
    with urllib.request.urlopen(req, timeout=12) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    mercado = get_json("/api/mercado")
    uva = (mercado.get("indicadores") or {}).get("uva") or {}
    print(f"UVA oficial BCRA hoy: ${uva.get('valor')} (fecha: {uva.get('fecha')})")

    cotizacion = get_json(
        "/api/v1/cotizar",
        {"p": "personal", "m": 3000000, "a": 2, "sueldo": "nacion"},
    )
    ofertas = cotizacion.get("ofertas") or []
    print("\nTop 5 opciones para $3.000.000 a 24 meses (ordenadas por menor CFT real con IVA):")
    for idx, of in enumerate(ofertas[:5], 1):
        banco = of.get("banco_nombre")
        tna = of.get("tna_aplicada_pct")
        cft = of.get("cft_estimado_pct")
        cuota = int(of.get("cuota_real_cft_pesos") or 0)
        print(f"  {idx}. {banco}: TNA {tna}% -> CFT {cft}% | Cuota real c/IVA: ${cuota:,.0f}")

    print("\nSimulación completa sin ceder datos: https://cuotora.com/comparador")


if __name__ == "__main__":
    main()
