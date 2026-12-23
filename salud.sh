#!/bin/bash
# Chequeo de salud de la EliteBook

FECHA=$(date "+%Y-%m-%d %H:%M")
DISCO=$(df / --output=pcent | tail -1 | tr -d ' %')
RAM_LIBRE=$(free -m | awk '/Mem:/ {print $7}')

echo "===== Reporte $FECHA ====="
echo "Disco usado: $DISCO%"
echo "RAM disponible: $RAM_LIBRE MB"

if [ "$DISCO" -gt 80 ]; then
  echo "⚠️  ALERTA: el disco está casi lleno"
else
  echo "✅ Disco OK"
fi

if systemctl is-active --quiet ssh; then
  echo "✅ SSH funcionando"
else
  echo "❌ SSH caído"
fi
