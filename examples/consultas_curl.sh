#!/usr/bin/env bash
# Ejemplos rápidos con cURL contra la API pública y el servidor MCP de Cuotora (https://cuotora.com)

echo "1) Valor UVA e indicadores BCRA del día:"
curl -s "https://api.cuotora.com/api/mercado" | head -c 400
echo -e "\n"

echo "2) Cotizar préstamo PyME de $15.000.000 a 2 años (IVA reducido 10,5%):"
curl -s "https://api.cuotora.com/api/v1/cotizar?p=pyme&m=15000000&a=2" | head -c 500
echo -e "\n"

echo "3) Invocar herramienta MCP (JSON-RPC 2.0) para consultar indicadores BCRA:"
curl -s -X POST "https://api.cuotora.com/mcp" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"indicadores_bcra_hoy","arguments":{}}}'
echo ""
