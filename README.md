# 🐧 DevOps Lab

Mi laboratorio de aprendizaje DevOps en una HP EliteBook con Linux Mint, administrada por SSH.

## 🚨 Proyecto: alertas por Telegram
`salud.py` revisa el disco y los servicios cada 5 minutos con cron. Avisa a Telegram solo cuando algo falla o se recupera.

## Otros archivos
- `salud.sh`: reporte rápido de disco, RAM y SSH.
- `latido.sh`: servicio de prueba para systemd.

## Seguridad
El token de Telegram se guarda fuera del repositorio, en un archivo que solo mi usuario puede leer.

## Tecnologías
Linux, Bash, Python, systemd, cron, SSH, ufw, Git y la API de Telegram.
