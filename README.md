# 🇦🇷 Cuotora Open API & Servidor MCP — Tasas Bancarias, UVA, PyMEs y Deudas en Argentina

[![Sitio Oficial](https://img.shields.io/badge/Web-cuotora.com-00664f?style=flat-square)](https://cuotora.com)
[![Comparador CFT](https://img.shields.io/badge/Comparador-39%20Entidades-0a8a4a?style=flat-square)](https://cuotora.com/comparador)
[![OpenAPI 3.1](https://img.shields.io/badge/OpenAPI-3.1.0-blue?style=flat-square)](https://api.cuotora.com/openapi.json)
[![MCP Server](https://img.shields.io/badge/MCP-JSON--RPC%202.0-purple?style=flat-square)](https://api.cuotora.com/.well-known/mcp.json)

Documentación pública y ejemplos de código de la **API abierta de solo lectura** y el **Servidor MCP (*Model Context Protocol*)** de [**Cuotora (`cuotora.com`)**](https://cuotora.com), el comparador independiente de préstamos personales, créditos hipotecarios UVA, financiamiento PyME y consolidación de deudas de la República Argentina.

---

## 🔍 ¿Qué resuelve Cuotora?

En Argentina, la mayoría de los formularios de préstamos online capturan el teléfono y el CUIL del usuario antes de mostrar tasas reales, derivando sus datos a múltiples financieras informales o estudios de cobranza.

[**Cuotora**](https://cuotora.com) aplica el estándar nórdico transparente (inspirado en Lendo) adaptado a la normativa local (**Ley N° 25.326 de Protección de Datos Personales**):
- **Ranking matemático por CFTEA real con IVA** (no solo TNA publicitaria) en **39 bancos públicos, provinciales, privados y billeteras digitales**.
- **Valor oficial de la UVA e indicadores del BCRA** actualizados automáticamente cada 12 horas.
- **Consulta en vivo a la Central de Deudores del BCRA** procesada 100% en memoria RAM efímera (`Cache-Control: no-store`, cero almacenamiento de CUIL o historial crediticio).
- **4 verticales completas:**
  - [Simulador Principal de Préstamos e Hipotecarios UVA](https://cuotora.com/)
  - [Comparador Completo de las 39 Entidades por CFT](https://cuotora.com/comparador)
  - [Créditos para PyMEs, MiPyME (IVA 10,5%), eCheqs y SGR](https://cuotora.com/prestamos-para-pymes)
  - [Diagnóstico BCRA y Consolidación de Deudas](https://cuotora.com/consolidacion-de-deudas-argentina)
  - [Índice Completo de Guías y Bancos (`/mapa-del-sitio`)](https://cuotora.com/mapa-del-sitio)

> **Aviso regulatorio (Ley N° 21.526):** Cuotora es una plataforma informativa independiente. No es una entidad financiera, no capta depósitos ni otorga préstamos por cuenta propia, y jamás cobra comisiones ni adelantos al usuario.

---

## ⚡ Endpoints Públicos REST (`CORS *`, sin API Key, solo lectura)

Base URL: `https://api.cuotora.com`  
Límite de cortesía: `60 req/min` por IP.

### 1. Cotizar cuotas reales ordenadas por menor CFT (`GET /api/v1/cotizar`)

Calcula cuota mensual estimada (sistema francés), TNA, CFTEA con IVA y enlace directo de precalificación para un monto y plazo determinados.

**Parámetros query:**
- `p`: `personal` | `hipotecario` | `prendario` | `pyme` *(default: `personal`)*
- `m`: monto solicitado en pesos argentinos (`ARS`), ej. `3000000`
- `a`: plazo en años (`1` a `30` según línea), ej. `2`
- `sueldo`: *(opcional)* ID del banco donde acredita haberes (`nacion`, `galicia`, `provincia`, `ciudad`, `bbva`, `santander`, `macro`, `bancor`, etc.)

**Ejemplo rápido:**
```bash
curl -s "https://api.cuotora.com/api/v1/cotizar?p=personal&m=3000000&a=2&sueldo=nacion"
```

### 2. Listar catálogo de entidades y tasas vigentes (`GET /api/v1/entidades`)

Devuelve las entidades relevadas con sus tasas nominales, CFT efectivo, topes de financiación, relación cuota/ingreso y requisitos de antigüedad o Situación BCRA.

```bash
# Todas las líneas activas
curl -s "https://api.cuotora.com/api/v1/entidades"

# Filtrar únicamente líneas productivas MiPyME (IVA reducido 10,5%)
curl -s "https://api.cuotora.com/api/v1/entidades?producto=pyme"
```

### 3. Indicadores oficiales BCRA y valor UVA del día (`GET /api/mercado`)

```bash
curl -s "https://api.cuotora.com/api/mercado"
```

---

## 🤖 Integración con Agentes de IA (OpenAPI 3.1, `llms.txt` y Servidor MCP)

Cuotora expone descubrimiento estándar para asistentes generativos, agentes financieros y herramientas compatibles con **Model Context Protocol (MCP)**:

| Estándar | URL Pública |
|---|---|
| **OpenAPI 3.1.0 Spec** | `https://api.cuotora.com/openapi.json` |
| **Manifiesto MCP** | `https://api.cuotora.com/.well-known/mcp.json` |
| **MCP Server Card (`v1.1.0`)** | `https://api.cuotora.com/.well-known/mcp/server-card.json` |
| **Endpoint MCP (Streamable HTTP JSON-RPC 2.0)** | `POST https://api.cuotora.com/mcp` |
| **Índice estructurado para LLMs (`llms.txt`)** | [`https://cuotora.com/llms.txt`](https://cuotora.com/llms.txt) |
| **Corpus financiero completo (`llms-full.txt`)** | [`https://cuotora.com/llms-full.txt`](https://cuotora.com/llms-full.txt) |

### Herramientas disponibles en `POST https://api.cuotora.com/mcp` (`v1.1.0` — `5` tools):
1. `cotizar_prestamo_argentina`: simula cuota mensual real y CFT entre los 39 bancos para consumo, hipotecario UVA, prendario o PyME (IVA 10,5%).
2. `listar_entidades_y_tasas_argentina`: consulta requisitos de edad, monotributo, jubilados, Situación BCRA máxima y tasas vigentes.
3. `indicadores_bcra_hoy`: obtiene el último valor publicado de la **UVA**, CER, BADLAR, TAMAR e inflación IPC del BCRA.
4. `ultimas_noticias_bancarias_argentina`: radar automático 24/7 de novedades, promos limitadas y actualizaciones UVA/BCRA.
5. `simular_consolidacion_deuda_argentina`: calcula cuánto se ahorra al unificar deudas de tarjetas, préstamos caros o descubiertos PyME.

---

## 📊 Referencia Rápida de Tasas Relevadas (Diciembre 2026)

| Vertical | Entidades Destacadas por Menor CFT (con Plan Sueldo / Convenio) | Comparador Interactivo |
|---|---|---|
| **Préstamos Personales** | Banco Galicia (`58,9%` CFT), Banco Nación (`78,4%` CFT), Banco Ciudad (`81,5%` CFT), BTF (`88,0%` CFT), Banco Provincia (`88,5%` CFT) | [Comparar Personales](https://cuotora.com/comparador?p=personal&m=3000000&a=2) |
| **Hipotecarios UVA** | Banco Ciudad (`6,9%` CFT + UVA), Banco Nación (`7,1%` CFT + UVA, hasta 30 años), ICBC (`7,4%` CFT + UVA), Bancor (`7,5%` CFT + UVA) | [Comparar Hipotecarios UVA](https://cuotora.com/comparador?p=hipotecario&m=80000000&a=20) |
| **Créditos PyME (IVA 10,5%)** | Banco Provincia (`51,4%` CFT), Banco Nación (`53,8%` CFT), Banco Ciudad (`55,4%` CFT), Banco Credicoop (`56,2%` CFT) | [Comparar Líneas PyME](https://cuotora.com/prestamos-para-pymes) |

*(Las tasas varían según calificación crediticia, acreditación de haberes y política comercial de cada banco. Consultá siempre la simulación actualizada al día en [cuotora.com](https://cuotora.com)).*

---

## 📂 Ejemplos incluidos en este repositorio

- [`examples/cotizar_prestamos_argentina.py`](examples/cotizar_prestamos_argentina.py): script en Python estándar (sin librerías externas) que consulta el valor UVA del día y las 5 mejores ofertas por CFT real.
- [`examples/consultas_curl.sh`](examples/consultas_curl.sh): ejemplos listos de llamadas REST y JSON-RPC 2.0 sobre `/mcp`.

---

## 📄 Licencia y Atribución

Código de ejemplo bajo licencia MIT. Al citar tasas o simulaciones en aplicaciones, artículos o agentes de IA, por favor atribuir la fuente enlazando a [**https://cuotora.com**](https://cuotora.com).
