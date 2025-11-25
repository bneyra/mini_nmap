# 🔍 Mini Nmap PRO — Escáner de Puertos Avanzado en Python
# ©️ Neyra Benjamin ~ https://github.com/bneyra

Mini-Nmap PRO es una herramienta educativa que replica características esenciales de Nmap:
escaneo de puertos, descubrimiento básico de servicios, multithreading, cálculo de RTT y
exportación de resultados en CSV y JSON.

<p align="center">
  <img src="assets/logo.png" width="250">
</p>

El objetivo del proyecto es demostrar conocimientos sobre:
- Networking (TCP handshake, sockets)
- Paralelización (ThreadPoolExecutor)
- Banner grabbing
- Manejo de argumentos
- Estructura profesional de herramientas de seguridad

> ⚠️ ¡CUIDADO! Uso ético: este script es solo para fines educativos y debe ejecutarse únicamente sobre
infraestructura propia o explícitamente autorizada.

---

## 🚀 Funcionalidades

- ✔ Escaneo TCP de puertos individuales, listas o rangos  
- ✔ Multithreading configurable (hasta cientos de hilos)  
- ✔ Cálculo de RTT por puerto  
- ✔ Banner grabbing (HTTP, SSH, etc.)  
- ✔ Output en **CSV** y **JSON**  
- ✔ Compatible con IPs y dominios  

---

## 📦 Instalación

Requisitos:

- Python 3.8+
- No necesita librerías externas

Cloná el repositorio:

```bash
git clone https://github.com/bneyra/mini_nmap.git
cd mini_nmap

## 🛠️ Uso

```bash
python3 mini_nmap.py <target> -p <puertos> -t <threads> --timeout <segundos>

Ejemplos de uso

#Escanear localhost puertos 1 al 200
python3 mini_nmap.py 127.0.0.1 -p 1-200

#Escanear scanme.nmap.org puertos 80, 443 y 22
python3 mini_nmap.py scanme.nmap.org -p 80,443,22

#Con 200 hilos (rápido)
python3 mini_nmap.py scanme.nmap.org -p 1-500 -t 200

#Salida 
target,port,state,rtt,banner
scanme.nmap.org,22,open,0.051232,"SSH-2.0-OpenSSH_6.6.1"
scanme.nmap.org,80,open,0.024882,"HTTP/1.1 200 OK"

⚖️ Disclaimer
Este proyecto es solo educativo.
No escanees hosts sin autorización.