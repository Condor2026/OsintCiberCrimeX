#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OSINT Crimen + Cyber v1.21.0 — Toolkit OSINT dual (crimen organizado / ciberataques)
BY: CONDOR2026
Cambios v1.21.0 respecto a v1.19.1 (todo aditivo: no se elimina ninguna función):
  · MENSAJES EN ESPAÑOL/INGLÉS: cada mensaje en otro alfabeto (chino, japonés, coreano, ruso, árabe…)
    lleva una etiqueta 🈶 con el idioma detectado, y el panel puede TRADUCIRLOS AUTOMÁTICAMENTE al
    idioma elegido (ES/EN del selector de arriba) o con "Traducir esta página ahora". Pide
    consentimiento una vez (el texto se envía a Google Translate / MyMemory).
  · RENDIMIENTO: tg_extract ~5x más rápido (prefiltro de países; antes ~140 regex por mensaje),
    por lo que los escaneos y la migración de IOCs van mucho más rápido. Las estadísticas de
    mensajes e IOCs se cachean mientras la base no cambie (recargar el panel pasa de ~1,5 s a
    milisegundos). Las estadísticas de IOCs ya no recorren 200.000 filas duplicadas en Python.
  · PUERTO FIJO: al abrir el panel cierra solo la copia anterior de la tool que ocupe el puerto (nunca otros programas).
  · tg_channels.txt: también se busca junto al programa; el aviso es informativo y hay un botón que crea el archivo
    con la lista incluida (nunca sobrescribe uno existente).
  · FILTRO DE IDIOMA en Mensajes (chino/japonés, coreano, ruso, árabe, cualquier alfabeto no latino).
  · RESUMEN (KPIs) arriba del panel, botón "volver arriba" y atajo "/" para buscar en los mensajes.
  · ESTADO "error" SIN FALSOS POSITIVOS: el estado de un canal ya no pasa de ok a error si ya tiene mensajes
    leídos (un intento fallido, p. ej. por el límite de Telegram, solo queda anotado como aviso con su motivo).
    Al abrir la base se corrigen una vez los canales que ya estaban marcados error teniendo mensajes. El
    directorio de nombres muestra la columna "Motivo" y hay un modo "Reintentar solo los que dieron error".
  · LISTA EN VIVO COMPLETA: durante el escaneo, cada canal verificado aparece en una lista con TODOS los resultados
    (antes solo se veían los últimos 15 aunque el contador marcara cientos), filtrable por estado y por texto, y
    se conserva al terminar el escaneo.
  · BOTÓN "📋 Escanear solo mi lista": escanea únicamente tu lista (tg_channels.txt + la incluida en el programa, con las
    variantes de sus nombres), sin el diccionario ni los canales citados en mensajes. Así no se mezclan.
  · MI LISTA DESDE EL PANEL: cuadro para añadir nombres (uno por línea; @usuario, t.me/usuario o +invitación) que se
    guardan en tg_channels.txt sin tocar el código fuente; "Añadir y escanear" los lee al momento.
  · BUSCADOR (portada y resultados): tiempo límite global (una fuente lenta ya no bloquea la página; OSINT_SEARCH_DEADLINE,
    35 s por defecto), panel "Fuentes consultadas" (estado, resultados y tiempo por fuente), caché de 10 min con botón
    "↻ Actualizar", filtros/orden/exportación (JSON, CSV y STIX 2.1) de los resultados, caja "En tu base local"
    (mensajes, IOCs y canales de Telegram que coinciden), autocompletado y paleta de comandos (Ctrl+K), página
    /herramientas (extractor de IOCs, defang/refang, decodificador, fechas, hashes, IP/CIDR; todo en tu navegador).
  · ANTI-ATASCOS DEL ESCÁNER (el "se queda parado horas y al parar/reiniciar funciona"): (1) cada petición tiene un tope TOTAL
    de tiempo y tamaño (antes un servidor que goteaba datos la dejaba colgada para siempre); (2) la compuerta de peticiones
    recupera los permisos de peticiones colgadas (antes 2 colgadas con límite 2 bloqueaban a todos los demás canales);
    (3) un vigilante reinicia la compuerta solo si pasan 2 minutos sin completar ningún canal. Variables:
    OSINT_TG_HARD_TIMEOUT (30 s) y OSINT_TG_STALL_SECS (120 s).
  · LISTA INTERNA ACTUALIZADA: añadidos 66 nombres que faltaban (ahora contiene los 647 nombres únicos de tu lista actual,
    sin quitar ninguno de los que ya tenía).
  · ESCANEO "TODOS LOS CANALES": el modo por defecto ya es "Todos" (antes "Incremental" saltaba en silencio los canales
    comprobados hace poco —sin vista previa 7 días, inactivos 30, vacíos 3— y por eso solo se leían unos 300). Encima del
    botón hay un plan con cuántos canales se escanean en cada modo y cuántos se saltan y por qué.
  · FUENTES: RansomLook y URLhaus arreglados (sus URLs antiguas daban 404/410; ahora con alternativas); las fuentes con URL
    retirada se saltan 24 h en vez de dar error cada vez; los 46 feeds de prensa y MITRE ATT&CK van con caché (memoria/disco)
    y se precargan al arrancar; lo que tarde más del tiempo límite se guarda igualmente (↻ Actualizar). NUEVAS (sirven en
    Crimen y Cyber): MISP Galaxy (actores y ransomware con alias), Hacker News, Have I Been Pwned (brechas), ICIJ Offshore
    Leaks, InSight Crime, Bing Noticias y GitHub. Un 404/410 de una fuente ya no se muestra como un error cada vez.
  · BUSCADOR MÁS PRECISO Y CON MÁS COBERTURA: sintaxis "frase exacta", +obligatorio, -excluir y A OR B; puntuación de
    relevancia (🎯 %, con el motivo) y selector para ocultar lo poco relevante; tolerancia a erratas (lokbit → LockBit),
    transliteración cirílico/árabe/griego → latino, nombres ofuscados (n0name), variantes sin prefijos genéricos
    ("cartel de…"), 🔬 búsqueda profunda, resultados completados con tu propia base y "¿Quisiste decir…?".
  · UTILIDADES DEL BUSCADOR (Crimen y Cyber): reconocimiento de indicadores (IP, dominio, URL, hash, CVE, correo) con lo que
    dice tu base de Telegram (citas, canales, grupos, C2) sin consultar fuentes de entidades; "Pivotes OSINT" (enlaces y
    dorks distintos para crimen y cyber); informe en Markdown; seguimiento ⭐ con etiquetas y notas (/seguimiento);
    búsqueda por lotes (/lote); operadores en la búsqueda (pais:MX tipo:org senalado:si).
  · TRADUCTOR ES / EN / PT (selector de arriba): ahora SÍ traduce. Traduce la interfaz entera al idioma elegido (español es
    el original; vuelve a él al instante) y los mensajes de Telegram en otro idioma/alfabeto, de forma automática y sin
    pedir permiso (interruptor para apagarlo). Las traducciones se guardan en la base (tabla tr_cache): la segunda vez
    es instantáneo y no se vuelve a enviar nada. Los JSON/CSV de mensajes incluyen "texto_traducido" (botones
    "JSON traducido" / "CSV traducido"). OSINT_NO_EXTERNAL_TRANSLATE=1 lo desactiva todo.
  · ACENTO ROJO: botones principales, pestaña activa, marcadores de sección, barra de progreso, tarjetas alternas del
    resumen y parte de los nodos de la red de fondo (rojos claros para el texto, intensos solo para fondos/bordes,
    con texto blanco y buen contraste). Cian para enlaces y datos.
  · LECTURA FÁCIL (botón "Aa" de arriba): letra más grande y espaciada, tipografía Verdana, líneas más altas, sin fondo
    animado ni transiciones, más contraste y enlaces subrayados. Pensado para dislexia y TDAH; se recuerda entre visitas.
  · ANCHO AMPLIO: el panel usa hasta ~95 % de la pantalla (antes 1120 px fijos: con zoom se veía como en un móvil);
    los mensajes se reparten en columnas en pantallas anchas.
  · RED NEURONAL DE FONDO: más nodos y conexiones (según el tamaño de pantalla) y más visibles. Se arregló un fallo
    de v1.20.0 que la tapaba. Recuerda: solo se dibuja con "Ahorro: OFF" (botón de arriba).
  · PANEL MÁS ORDENADO: fondo continuo (ya no se corta), formularios del escáner alineados, lista de
    grupos en un recuadro con scroll (antes alargaba la página con ~700 etiquetas), la barra de
    secciones resalta dónde estás y "Ficha" solo aparece cuando hay un grupo abierto.

Cambios v1.19.1 respecto a v1.19.0:
  · Ritmo inicial prudente: empieza con pocas peticiones a la vez (12) y sube sola mientras Telegram
    responde bien; ante un 429 baja a la mitad y añade un retraso aleatorio que se va relajando.
    Así se busca el ritmo que Telegram tolera en vez de provocar el límite.
  · La versión se ve en el panel (tarjeta del escáner), al arrancar el servidor y con --version.

Cambios v1.19.0 respecto a v1.18.0:
  · SIN ESPERAS LARGAS ANTE EL LÍMITE DE TELEGRAM (como Andrómeda): antes se obedecía el
    "Retry-After" de Telegram (podía ser de HORAS). Ahora, ante un 429, el hilo cambia de
    identidad (otro User-Agent, otra sesión/cookies, otros idiomas/referer y, si hay,
    otro proxy) y reintenta tras 2, 4, 8 s (+azar). Nunca espera más de 15 s por petición.
  · Identidad por hilo que además se renueva sola cada 25-60 peticiones ("parecer otro usuario").
  · Proxies opcionales: OSINT_PROXIES=http://h:p,... o archivo proxies.txt (como PROXY_LIST de Andrómeda).
  · Los canales que siguen limitados pasan a las pasadas de reintento en vez de bloquear el escaneo.

Cambios v1.18.0 respecto a v1.17.0:
  · BUSCADOR INDIVIDUAL DE GRUPO con escaneo: escribe el nombre y lanza un escaneo NUEVO
    de sus canales aunque ya lo hayas hecho (botón también en la ficha del grupo).
  · TODOS LOS NOMBRES, TAL CUAL: la lista de canales (592, incluida en el programa y/o
    tg_channels.txt) + los nombres del diccionario se registran y se escanean sin filtrar.
    Directorio completo y buscable en el panel. Variantes (BlackAxe/Black_Axe…) de los
    nombres que no son un usuario válido.
  · ENLACES +: se abren (página pública de la invitación: título, descripción, miembros,
    foto y, si enlaza a una vista previa, sus mensajes). Estado "invitacion".
  · ESCANEO COMPLETO SIN PÉRDIDAS: con "todos los hilos" el programa regula solo cuántas
    peticiones van a la vez (baja con 429/timeouts y sube si todo va bien) y reintenta
    los canales con error en hasta 2 pasadas más. El grupo se deduce también del título.
  · Seguridad: los CSV neutralizan fórmulas (=, +, -, @) para que no se ejecuten en Excel.

Cambios v1.17.0 respecto a v1.16.0:
  · BOTONES DE LIMPIAR por panel (🗑): cada panel borra SOLO sus datos, sin afectar a
    los demás (Escáner, Mensajes, IOCs y C2, Grupos, Canales, base crime/cyber, historial),
    más borrado individual de búsquedas, mensajes, IOCs y entidades. Pide confirmación.
    Los IOCs guardan su contexto propio: borrar mensajes no borra IOCs y viceversa.
  · Seguridad: User-Agent identificable (UA); el panel solo arranca en localhost salvo
    OSINT_ALLOW_REMOTE_WEB=1; las rutas de exportación deben quedar dentro del directorio
    de trabajo; OSINT_NO_EXTERNAL_TRANSLATE=1 desactiva la traducción externa de terminal.
  · Traductor: textos largos en inglés se traducen por trozos (antes fallaban).

Cambios v1.16.0 respecto a v1.15.0:
  · ESCÁNER: de nuevo se eligen los valores (páginas, hilos, pausa) en desplegables
    con "Todas/Todos" y "Otro…" (cualquier número). Sin topes.
  · SECCIÓN "IOCs y C2" en el panel único /telegram: IPs, dominios, URLs, hashes
    (MD5/SHA1/SHA256), emails y CVE extraídos de los mensajes; marca de C2 por
    contexto (c2, c&c, beacon, loader, cobalt strike, botnet…), grupos y canales que
    los citan, primera/última vez, reputación local (Feodo/URLhaus de tu base y IPs
    de Andrómeda), filtros, gráficos y exportación (/api/iocs, /iocs.csv, /iocs.txt).

Cambios v1.15.0 respecto a v1.14.0:
  · ARREGLO DE ARRANQUE: una f-string con barra invertida solo compilaba en Python
    3.12+. Ahora es compatible con Python 3.8+.
  · LISTA DE CANALES TAL CUAL: tg_channels.txt se lee sin filtrar ni cambiar nada
    (solo se quita t.me/ y @): invitaciones +hash, espacios, mayúsculas, nombres raros.
  · SCRAPING = LÓGICA DE ANDRÓMEDA: JSON (embed) → directo (t.me/s) → RSS
    (tg.i-c-a.su, rsshub, rss-bridge), mismos headers/user-agents, mismo criterio de
    canal inactivo. Sin nombres inventados con sufijos.
  · SIN LÍMITES: todas las páginas (0 = hasta el principio del canal) y todos los
    hilos (0 = uno por canal). Si Telegram responde 429, pausa automática (no se cae).
  · METADATOS: ID del canal (si la página lo expone), fecha de creación, renombres,
    contadores (subs/fotos/vídeos/archivos/enlaces), verificado, primera/última publicación.
  · UN SOLO PANEL: /telegram reúne escáner, gráficos, mensajes, grupos y canales.
  · Botones: el POST usa token propio (ya no falla con "origen no permitido").
  · Menos calor: modo ahorro (sin animación ni desenfoques), sondeo adaptativo.

Cambios v1.14.0 respecto a v1.13.0:
  · ESCÁNER DE TELEGRAM DESDE EL PANEL: botón "Escanear todos los canales" (en
    /escaner, /grupos y /mensajes). Corre en segundo plano, de un golpe y sin
    pasos manuales; barra de progreso, contadores, últimos canales, ETA y botón
    Parar. Modos: incremental, forzar (también canales vacíos/sin vista previa), errores (reintenta solo los que fallaron), lista (solo tu lista)
    y profundo (recorre más historial). Opción de incluir canales citados en
    mensajes. Si se corta, el siguiente clic continúa por los pendientes.
  · Terminal: --tg-update --tg-all (sin límite) y --tg-force; en el menú t → 1
    escribe "todos". POST protegido contra otros orígenes (solo el propio panel).

Cambios v1.13.0 respecto a v1.12.0:
  · MENSAJES DE TELEGRAM "ESTILO ANDRÓMEDA": cada mensaje se clasifica con las
    mismas reglas que Andrómeda (ddos, botnet, ransomware, malware, phishing,
    exploit, filtración, …; amenaza de SALUD 🏥 y ENERGÍA ⚡).
    · Terminal: alertas con icono/colores, tabla de eventos y estadísticas con
      barras (menú t → 7, o --feed, --feed-table, --feed-stats).
    · Panel: /mensajes (contadores, filtros, gráficos, tarjetas, traducir,
      paginación), /api/mensajes (JSON con la estructura de eventos de
      Andrómeda) y /mensajes.csv.

Cambios v1.12.0 respecto a v1.11.0:
  · TELEGRAM COMO FUENTE del buscador (modo CYBER): lee la base local y descubre
    canales públicos por nombre (solo lectura pasiva).
  · DESCUBRIMIENTO PASIVO: si buscas un grupo que no tienes, prueba nombres de
    canal derivados (variantes + sufijos) y los canales citados en mensajes ya
    descargados (@usuario, t.me/...). Solo guarda los verificados.
  · PANEL /grupos: lista completa de grupos (desplegable + buscador + filtros
    por tipo) y canales; GRÁFICOS (top grupos, tipos, actividad global, estado
    de canales, países, hashtags, dominios). /grupo: actividad mensual/diaria,
    mapa de calor día×hora, canales, IOCs, co-menciones.

Cambios v1.11.0 respecto a v1.10.1:
  · TELEGRAM PASIVO (solo lectura): lee la vista pública t.me/s/<canal> de los
    canales de tg_channels.txt (sin cuenta, sin unirse, sin escribir). Guarda
    mensajes, menciones de grupos e IOCs (IPs, dominios, CVE, hashtags, países)
    en tablas NUEVAS (tg_*). No toca las tablas anteriores.
  · HISTORIA DE GRUPOS: ficha por grupo con primera/última aparición, actividad
    por mes, picos, canales y cambios de nombre, IOCs, grupos co-mencionados,
    eventos de otras fuentes (sanciones, evidencias) y datos de Andrómeda
    (lectura de ANDROMEDA_DIR, nunca se modifica).
  · Terminal: menú "t". Web: /grupos y /grupo?name=. CLI: --tg-update,
    --tg-stats, --tg-import, --group, --groups.

Cambios v1.10.1 respecto a v1.10.0:
  · COLORES POR TIPO EN MODO CYBER: cada entidad se clasifica en Grupos/APT,
    Ransomware, Malware, Botnets, DDoS o Campañas y mantiene siempre su color
    (terminal, tarjetas, ficha, historial, ejemplos, leyenda y gráfico de tipos).
    Solo afecta a la visualización: no cambia la base de datos.

Cambios v1.10.0 respecto a v1.9.0:
  · MEMORIA DE BÚSQUEDAS: nueva tabla `search_hits` que guarda un snapshot de
    las entidades devueltas por cada búsqueda. Al abrir una búsqueda antigua,
    el panel la sirve desde la base de datos (sin volver a consultar fuentes)
    y permite "Actualizar en vivo" con un solo clic.
  · HISTORIAL SECUNDARIO:
      - Panel web: nueva ruta /historial con buscador, filtros (modo, fecha,
        nº resultados), paginación y botones "Ver" / "Ver en vivo".
      - Terminal: menú 3 ampliado con submenú (ver últimas, buscar en
        historial, ver detalle, borrar, exportar a JSON).
  · Nada eliminado: diccionario de crackers, fix GDELT, CSP, traducciones,
    mapa, servicios, dossier, GraphML y watchlist siguen intactos.

Cambios v1.9.0 respecto a v1.8.0:
  · Fix GDELT: headers de navegador reales, Accept-Language, timeout propio y
    mensaje de error más claro cuando la API devuelve HTML/limit.
  · Prensa/RSS sin tope duro: per_source es sugerencia, no límite.
  · CRACKER_DICT: diccionario semilla de grupos/crackers cyber.

Notas de mantenimiento (v1.8.0):
  · Punto 6: CyberRansomwatchSource marcada como ARCHIVED.
  · Punto 7: SPARQL de Wikidata con QIDs validados con re.fullmatch.
  · Punto 10: CSP + Permissions-Policy en el panel web.
  · Servicios: portfolio Threat Intelligence as a Service + contacto + repos.
"""
from __future__ import annotations

import argparse, hashlib, html, json, os, re, sqlite3, sys, textwrap
import base64, copy, csv, gzip, io, ipaddress, math, random, secrets, statistics, uuid, zlib
from email.utils import parsedate_to_datetime
import time, traceback, unicodedata, urllib.error, urllib.parse
import urllib.request, webbrowser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Condition, Event, Lock, Thread, local
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape as xml_escape

APP_NAME = "OSINT Crimen + Cyber"
APP_VERSION = "1.21.0"
DB_PATH = os.environ.get("OSINT_DB", "osint_crimen.db")
# Variables de entorno (todas opcionales):
#   OSINT_DB=ruta.db                 base de datos SQLite (por defecto osint_crimen.db)
#   OSINT_CRACKER_DICT=ruta.txt      diccionario de grupos/crackers externo
#   OSINT_TG_CHANNELS=ruta.txt       lista de canales de Telegram (por defecto tg_channels.txt)
#   ANDROMEDA_DIR=ruta               carpeta "datos" de Andrómeda (solo lectura)
#   OSINT_ALLOW_REMOTE_WEB=1         permite arrancar el panel web en un host que no sea localhost (con aviso)
#   OSINT_NO_EXTERNAL_TRANSLATE=1    desactiva la traducción externa desde terminal (no envía texto a Google/MyMemory)
#   OSINT_TG_MAX_WAIT=15             máximo de segundos que espera un hilo tras un 429 de Telegram (por defecto 15)
#   OSINT_PROXIES=http://h:p,...     proxies opcionales para rotar de identidad (o un archivo proxies.txt / OSINT_PROXY_FILE)
# User-Agent identificable para fuentes oficiales (OFAC, FBI, Wikidata…). La rotación de User-Agents de
# navegador que se usa para Telegram (_TG_UAS) es independiente y no se toca.
UA = "OSINTCrimenCyber/" + APP_VERSION + " (+https://github.com/Condor2026/osint-crimen-cyber)"
HTTP_TIMEOUT = 40
HTTP_RETRIES = 3
MAX_WORKERS = 22
CACHE_TTL = 3600

OPENSANCTIONS_PATH = "opensanctions_crime.jsonl"
UN_CACHE_PATH = "un_consolidated.xml"
OFAC_CACHE_PATH = "ofac_sdn.xml"
WATCH_DIR = "watch_state"

CRACKER_DICT_PATH = os.environ.get("OSINT_CRACKER_DICT", "cracker_dict.txt")

MODE_CRIME = "crime"
MODE_CYBER = "cyber"

DISCLAIMER = ("Coincidencia textual automática: que un nombre aparezca en una fuente "
              "no implica vinculación ni responsabilidad. Verifica siempre en la fuente original.")

EXAMPLES = {
    MODE_CRIME: {
        "Cárteles y maras": ["Cartel de Sinaloa","CJNG","Los Zetas","Tren de Aragua",
            "MS-13","Barrio 18","Cartel de Medellín","La Familia Michoacana"],
        "Mafias": ["Cosa Nostra","Camorra","Ndrangheta","Yakuza","Tríadas","Bratva"],
        "Terrorismo yihadista": ["Al Qaeda","Estado Islámico","Hezbolá","Hamás",
            "Boko Haram","Al Shabaab"],
        "Guerrillas": ["FARC","ELN","AUC","Sendero Luminoso","Houthis","Talibán"],
    },
    MODE_CYBER: {
        "APT y grupos estatales": ["Lazarus Group","APT28","Fancy Bear","Cozy Bear",
            "APT41","Sandworm","APT29","Kimsuky","Charming Kitten","OceanLotus",
            "APT10","Turla","Volt Typhoon","Salt Typhoon","Midnight Blizzard"],
        "Hacktivistas pro-rusos": ["KillNet","NoName057(16)","DarkStorm Team",
            "XakNet","Solntsepek","Beregini","Joker DPR","CyberArmyofRussia_Reborn",
            "Matryoshka 424","FromRussiaWithLove","Zarya","Anonymous Sudan",
            "Handala","UserSec","DDoSia"],
        "Ransomware": ["LockBit","REvil","Conti","DarkSide","BlackCat","Cl0p",
            "Hive","Black Basta","Royal","Akira","RansomHub","Play","Medusa",
            "Qilin","Hunters International","Rhysida","Cactus"],
        "Malware y botnets": ["Emotet","TrickBot","QakBot","Mirai","Cobalt Strike",
            "AgentTesla","RedLine Stealer","Raccoon Stealer","AsyncRAT","IcedID",
            "BazarLoader","BumbleBee","Pikabot","Latrodectus"],
        "Campañas conocidas": ["SolarWinds","Log4Shell","ProxyLogon","ProxyShell",
            "WannaCry","NotPetya","Colonial Pipeline","Kaseya","MOVEit",
            "3CX Supply Chain","Citrix Bleed"],
    },
}

class C:
    R = "\033[0m"; B = "\033[1m"; D = "\033[2m"
    RED = "\033[91m"; GRN = "\033[92m"; YEL = "\033[93m"
    BLU = "\033[94m"; MAG = "\033[95m"; CYN = "\033[96m"; WHT = "\033[97m"

def cprint(msg="", color=None, bold=False, end="\n"):
    prefix = ""
    if bold: prefix += C.B
    if color: prefix += color
    print(f"{prefix}{msg}{C.R}" if prefix else msg, end=end)

def hr(char="─", n=78, color=C.D): cprint(char * n, color)

def banner():
    os.system("cls" if os.name == "nt" else "clear")
    art = r"""
   ██████╗ ███████╗██╗███╗   ██╗████████╗
  ██╔═══██╗██╔════╝██║████╗  ██║╚══██╔══╝
  ██║   ██║███████╗██║██╔██╗ ██║   ██║
  ██║   ██║╚════██║██║██║╚██╗██║   ██║
  ╚██████╔╝███████║██║██║ ╚████║   ██║
   ╚═════╝ ╚══════╝╚═╝╚═╝  ╚═══╝   ╚═╝
     C R I M E N   +   C Y B E R
"""
    cprint(art, color=C.CYN, bold=True)
    cprint(f"   {APP_NAME} v{APP_VERSION}   ·   {len(SOURCES)} fuentes   ·   {DB_PATH}", color=C.D)
    print()

# ------------------------------------------------------------------------------
# Utilidades de texto
# ------------------------------------------------------------------------------

def strip_accents(s):
    if not s: return ""
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")

def norm_name(s):
    s = strip_accents(s or "").lower().strip()
    s = re.sub(r"[^\w\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def clean_html(s):
    if not s: return ""
    return re.sub(r"<[^>]+>", "", html.unescape(s)).strip()

def truncate(s, n=180):
    if not s: return ""
    s = " ".join(s.split())
    return s if len(s) <= n else s[:n-1] + "…"

def now_iso(): return datetime.now(timezone.utc).isoformat()

def ellipsize_mid(s, n=60):
    if not s or len(s) <= n: return s or ""
    h = n // 2
    return s[:h] + "…" + s[-h:]

def safe_url(u):
    """Solo http(s). Evita javascript:, data:, file:, etc. en href."""
    u = (u or "").strip()
    return u if re.match(r"^https?://", u, re.I) else ""

def _safe_export_path(path):
    """Valida que la ruta de salida quede DENTRO del directorio de trabajo (evita path traversal).
    Devuelve la ruta absoluta validada; lanza ValueError si está vacía, es una carpeta o queda fuera."""
    if path is None or not str(path).strip():
        raise ValueError("Ruta de exportación vacía.")
    base = os.path.realpath(os.getcwd())
    target = os.path.realpath(os.path.join(base, str(path).strip()))
    try:
        inside = os.path.commonpath([os.path.normcase(base), os.path.normcase(target)]) == os.path.normcase(base)
    except ValueError:                       # p. ej. otra unidad en Windows
        inside = False
    if not inside:
        raise ValueError("Ruta no permitida: '" + str(path) + "' queda fuera del directorio de trabajo (" + base +
                         "). Usa una ruta dentro de esa carpeta.")
    if os.path.isdir(target):
        raise ValueError("La ruta '" + str(path) + "' es una carpeta; indica un nombre de archivo.")
    return target

def relative_time(iso_str):
    try:
        t = datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
        if t.tzinfo is None: t = t.replace(tzinfo=timezone.utc)
        d = datetime.now(timezone.utc) - t
        s = int(d.total_seconds())
        if s < 60: return "ahora"
        if s < 3600: return f"hace {s//60} min"
        if s < 86400: return f"hace {s//3600} h"
        if s < 604800: return f"hace {s//86400} d"
        return t.strftime("%Y-%m-%d")
    except Exception:
        return iso_str[:10] if iso_str else ""

def query_variants(query, deep=False):
    """Variantes de la consulta, la original siempre primero."""
    q = " ".join((query or "").split())
    out = [q] if q else []
    def add(v):
        v = " ".join(v.split())
        if v and len(v) > 1 and v not in out: out.append(v)
    if len(q.split()) <= 2: add(q.replace(" ", ""))
    split = re.sub(r'(?<!^)(?=[A-Z][a-z])', ' ', q)
    split = re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', split)
    add(split)
    add(re.sub(r"[()]", "", q))
    try:
        add(strip_accents(translit(q)))                                   # sin acentos / cirílico, árabe o griego → latino
        add(deleet(q))                                                    # n0name → noname
        core = q
        for _ in range(2):                                                # "Cártel de Sinaloa" → "Sinaloa"
            core = re.sub(r"(?i)^(?:el|la|los|las|the|cartel|cártel|carteles|grupo|banda|bandas|organizacion|organización|clan|mafia|pandilla|gang|group|team)\s+"
                          r"(?:de\s+(?:la\s+|los\s+|las\s+|el\s+)?)?", "", core).strip()
        if core != q and len(core) >= 4: add(core)
        if deep and core:
            for suf in (" group", " gang", " cartel"): add(core + suf)
    except Exception:
        pass
    return out[:(14 if deep else 6)]

def word_in(needle, hay):
    """needle aparece en hay como palabra(s) completa(s) (ambos ya normalizados)."""
    if not needle or not hay: return False
    return re.search(r"(?<!\w)" + re.escape(needle) + r"(?!\w)", hay) is not None

def match_words(query, text):
    q = fold(query)
    t = fold(text)
    if not q or not t: return False
    if word_in(q, t): return True
    q_ns = q.replace(" ", "")
    if len(q_ns) >= 5:
        # "LockBit" ↔ "Lock Bit", "NoName057(16)" ↔ "NoName05716", pero NO "block bit"
        pat = r"(?<!\w)" + r"\s*".join(map(re.escape, q_ns)) + r"(?!\w)"
        if re.search(pat, t): return True
    words = [w for w in q.split() if len(w) > 2]
    if len(words) > 1 and all(word_in(w, t) for w in words): return True
    if len(q_ns) >= 5 and _fuzzy_window(q, t): return True            # erratas de 1-2 letras (lokbit ≈ lockbit)
    return False

# ------------------------------------------------------------------------------
# HTTP con caché, reintentos y bloqueo por URL (sin descargas duplicadas)
# ------------------------------------------------------------------------------

_http_cache: dict = {}
_http_lock = Lock()
_url_locks: dict = {}

def _url_lock(key):
    with _http_lock:
        return _url_locks.setdefault(key, Lock())

def _http_fetch(url, headers, retries, raw, timeout):
    last_err = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read()
            return data if raw else data.decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            last_err = e
            # 4xx (salvo 429) no se arregla reintentando
            if 400 <= e.code < 500 and e.code != 429: break
            time.sleep(1.2 * (i + 1))
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
            last_err = e
            time.sleep(1.2 * (i + 1))
    raise RuntimeError(f"{last_err} · {url.split('?')[0]}")

def http_get(url, params=None, headers=None, retries=HTTP_RETRIES,
             raw=False, use_cache=True, timeout=HTTP_TIMEOUT):
    if params:
        sep = "&" if "?" in url else "?"
        url = f"{url}{sep}{urllib.parse.urlencode(params)}"
    h = {"User-Agent": UA, "Accept": "application/json, application/xml, text/xml, text/html;q=0.8, */*;q=0.5"}
    if headers: h.update(headers)
    if not use_cache:
        return _http_fetch(url, h, retries, raw, timeout)
    key = (url, raw)
    with _url_lock(key):                      # un solo hilo descarga cada URL
        with _http_lock:
            hit = _http_cache.get(key)
        if hit and (time.time() - hit["t"]) < CACHE_TTL:
            return hit["d"]
        data = _http_fetch(url, h, retries, raw, timeout)
        with _http_lock:
            _http_cache[key] = {"t": time.time(), "d": data}
        return data

def fan_out(fn, jobs, workers=8):
    """Ejecuta fn(*job) en paralelo y junta las listas. Falla solo si TODOS fallan."""
    out, fails, last = [], 0, None
    if not jobs: return out
    with ThreadPoolExecutor(max_workers=max(1, min(workers, len(jobs)))) as ex:
        futs = [ex.submit(fn, *j) for j in jobs]
        for f in as_completed(futs):
            try: out.extend(f.result())
            except Exception as e: fails += 1; last = e
    if fails == len(jobs):
        raise RuntimeError(f"todas las peticiones fallaron ({last})")
    return out

def _local(tag):
    return tag.rsplit("}", 1)[-1] if isinstance(tag, str) else ""

def parse_feed(xml_text, feed_name, desc_len=400):
    """RSS 2.0, RSS 1.0 (RDF) y Atom."""
    try: root = ET.fromstring(xml_text)
    except ET.ParseError as e: raise RuntimeError(f"XML inválido: {e}")
    out = []
    for node in root.iter():
        if _local(node.tag) not in ("item", "entry"): continue
        f, link = {}, ""
        for ch in node:
            n = _local(ch.tag)
            if n == "link":
                if ch.get("href"):
                    if not link or ch.get("rel") in (None, "alternate"): link = ch.get("href")
                elif ch.text and not link: link = ch.text.strip()
            elif n in ("title", "description", "summary", "content", "pubDate", "published", "updated") and n not in f:
                f[n] = ch.text or ""
        title = clean_html(f.get("title", ""))
        desc = clean_html(f.get("description") or f.get("summary") or f.get("content") or "")[:desc_len]
        pub = (f.get("pubDate") or f.get("published") or f.get("updated") or "")[:16]
        out.append({"name": title[:140], "type": "unknown", "description": desc or title,
                    "url": link, "title": f"{feed_name} · {pub}" if pub else feed_name,
                    "snippet": desc or title})
    return out

# ------------------------------------------------------------------------------
# Base de datos
# ------------------------------------------------------------------------------

SCHEMA = """
PRAGMA journal_mode=WAL;
PRAGMA synchronous=NORMAL;
CREATE TABLE IF NOT EXISTS entities (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL, name_norm TEXT NOT NULL,
    type TEXT NOT NULL DEFAULT 'unknown', category TEXT NOT NULL DEFAULT 'crime',
    description TEXT, country TEXT, wikidata_qid TEXT, created_at TEXT
);
CREATE INDEX IF NOT EXISTS idx_entities_norm ON entities(name_norm);
CREATE INDEX IF NOT EXISTS idx_entities_qid ON entities(wikidata_qid);
CREATE INDEX IF NOT EXISTS idx_entities_country ON entities(country);
CREATE INDEX IF NOT EXISTS idx_entities_category ON entities(category);
CREATE TABLE IF NOT EXISTS evidence (
    id INTEGER PRIMARY KEY, entity_id INTEGER NOT NULL, source TEXT NOT NULL,
    url TEXT, title TEXT, snippet TEXT, seen_at TEXT,
    category TEXT NOT NULL DEFAULT 'crime', UNIQUE(entity_id, source, url)
);
CREATE INDEX IF NOT EXISTS idx_evidence_entity ON evidence(entity_id);
CREATE INDEX IF NOT EXISTS idx_evidence_category ON evidence(category);
CREATE TABLE IF NOT EXISTS sanctions (
    id INTEGER PRIMARY KEY, entity_id INTEGER NOT NULL, list_name TEXT,
    program TEXT, source_url TEXT, listed_date TEXT
);
CREATE INDEX IF NOT EXISTS idx_sanctions_entity ON sanctions(entity_id);
CREATE TABLE IF NOT EXISTS aliases (
    id INTEGER PRIMARY KEY, entity_id INTEGER NOT NULL, alias TEXT,
    alias_norm TEXT, source TEXT
);
CREATE INDEX IF NOT EXISTS idx_aliases_norm ON aliases(alias_norm);
CREATE TABLE IF NOT EXISTS searches (
    id INTEGER PRIMARY KEY, query TEXT, ran_at TEXT, n_results INTEGER,
    category TEXT NOT NULL DEFAULT 'crime'
);
CREATE INDEX IF NOT EXISTS idx_searches_category ON searches(category);
CREATE INDEX IF NOT EXISTS idx_searches_ran_at ON searches(ran_at);
-- v1.10.0 — MEMORIA: snapshot de las entidades devueltas por cada búsqueda.
-- Permite abrir una búsqueda antigua sin volver a consultar las fuentes.
CREATE TABLE IF NOT EXISTS search_hits (
    id INTEGER PRIMARY KEY,
    search_id INTEGER NOT NULL,
    entity_id INTEGER NOT NULL,
    position INTEGER NOT NULL DEFAULT 0,
    n_sources INTEGER DEFAULT 0,
    n_evidence INTEGER DEFAULT 0,
    n_sanctions INTEGER DEFAULT 0,
    dict_score INTEGER DEFAULT 0,
    snapshot_name TEXT,
    snapshot_type TEXT,
    snapshot_desc TEXT,
    snapshot_country TEXT,
    FOREIGN KEY(search_id) REFERENCES searches(id) ON DELETE CASCADE
);
CREATE INDEX IF NOT EXISTS idx_search_hits_search ON search_hits(search_id);
CREATE INDEX IF NOT EXISTS idx_search_hits_entity ON search_hits(entity_id);
-- v1.11.0 — TELEGRAM PASIVO (tablas nuevas; no modifican las anteriores)
CREATE TABLE IF NOT EXISTS tg_channels (
    username TEXT PRIMARY KEY, title TEXT, description TEXT, subscribers TEXT,
    group_key TEXT, group_name TEXT, status TEXT NOT NULL DEFAULT 'pendiente',
    last_checked TEXT, first_checked TEXT, last_post_id INTEGER NOT NULL DEFAULT 0,
    n_messages INTEGER NOT NULL DEFAULT 0, last_error TEXT
);
CREATE INDEX IF NOT EXISTS idx_tg_channels_group ON tg_channels(group_key);
CREATE TABLE IF NOT EXISTS tg_channel_titles (
    id INTEGER PRIMARY KEY, username TEXT NOT NULL, title TEXT NOT NULL, seen_at TEXT,
    UNIQUE(username, title)
);
CREATE TABLE IF NOT EXISTS tg_messages (
    id INTEGER PRIMARY KEY, channel TEXT NOT NULL, msg_id INTEGER NOT NULL,
    posted_at TEXT, text TEXT, views INTEGER, fwd_from TEXT, url TEXT, fetched_at TEXT,
    UNIQUE(channel, msg_id)
);
CREATE INDEX IF NOT EXISTS idx_tg_messages_channel ON tg_messages(channel);
CREATE INDEX IF NOT EXISTS idx_tg_messages_posted ON tg_messages(posted_at);
CREATE TABLE IF NOT EXISTS tg_mentions (
    id INTEGER PRIMARY KEY, message_id INTEGER NOT NULL, group_key TEXT NOT NULL,
    group_name TEXT, UNIQUE(message_id, group_key)
);
CREATE INDEX IF NOT EXISTS idx_tg_mentions_group ON tg_mentions(group_key);
CREATE TABLE IF NOT EXISTS tg_iocs (
    id INTEGER PRIMARY KEY, message_id INTEGER NOT NULL, kind TEXT NOT NULL, value TEXT NOT NULL,
    UNIQUE(message_id, kind, value)
);
CREATE INDEX IF NOT EXISTS idx_tg_iocs_value ON tg_iocs(kind, value);
CREATE INDEX IF NOT EXISTS idx_tg_iocs_msg ON tg_iocs(message_id);
CREATE TABLE IF NOT EXISTS tg_discovered (
    username TEXT PRIMARY KEY, found_in TEXT, first_seen TEXT, n_refs INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE IF NOT EXISTS tg_msg_class (
    message_id INTEGER PRIMARY KEY, tipo TEXT NOT NULL DEFAULT 'conversacion',
    salud INTEGER NOT NULL DEFAULT 0, energia INTEGER NOT NULL DEFAULT 0, palabras TEXT
);
CREATE INDEX IF NOT EXISTS idx_tg_msg_class_tipo ON tg_msg_class(tipo);
CREATE TABLE IF NOT EXISTS tg_channel_events (
    id INTEGER PRIMARY KEY, username TEXT NOT NULL, kind TEXT NOT NULL, text TEXT, at TEXT,
    UNIQUE(username, kind, at, text)
);
CREATE INDEX IF NOT EXISTS idx_tg_events_user ON tg_channel_events(username);
CREATE TABLE IF NOT EXISTS tg_scans (
    id INTEGER PRIMARY KEY, started TEXT, finished TEXT, modo TEXT, total INTEGER, ok INTEGER,
    errores INTEGER, nuevos INTEGER, segundos INTEGER, params TEXT
);
CREATE TABLE IF NOT EXISTS tg_probes (
    id INTEGER PRIMARY KEY, group_key TEXT NOT NULL, probed_at TEXT, n_probed INTEGER, n_found INTEGER
);
CREATE INDEX IF NOT EXISTS idx_tg_probes_group ON tg_probes(group_key);
CREATE TABLE IF NOT EXISTS meta (k TEXT PRIMARY KEY, v TEXT);
"""

def db_connect():
    c = sqlite3.connect(DB_PATH, timeout=30)
    c.row_factory = sqlite3.Row
    c.execute("PRAGMA foreign_keys = ON")
    try:
        c.executescript(SCHEMA)
    except sqlite3.OperationalError as e:
        if "no such column" in str(e):
            for tbl in ("entities", "evidence", "searches"):
                try:
                    cols = [r[1] for r in c.execute(f"PRAGMA table_info({tbl})").fetchall()]
                    if "category" not in cols:
                        c.execute(f"ALTER TABLE {tbl} ADD COLUMN category TEXT NOT NULL DEFAULT 'crime'")
                except Exception: pass
            c.commit()
            c.executescript(SCHEMA)
        else: raise
    _tg_migrate(c)
    return c

_TG_NEW_COLS = [("channel_id", "TEXT"), ("created_at", "TEXT"), ("first_post_at", "TEXT"), ("last_post_at", "TEXT"),
                ("counters", "TEXT"), ("verified", "INTEGER"), ("photo_url", "TEXT"), ("via", "TEXT"), ("handle", "TEXT"), ("origen", "TEXT")]

def _tg_migrate(c):
    """Añade columnas de metadatos a tg_channels en bases creadas con versiones anteriores."""
    try:
        cols = {r[1] for r in c.execute("PRAGMA table_info(tg_channels)")}
        for name, typ in _TG_NEW_COLS:
            if name not in cols: c.execute(f"ALTER TABLE tg_channels ADD COLUMN {name} {typ}")
        icols = {r[1] for r in c.execute("PRAGMA table_info(tg_iocs)")}
        if "c2" not in icols: c.execute("ALTER TABLE tg_iocs ADD COLUMN c2 INTEGER NOT NULL DEFAULT 0")
        if "ctx" not in icols: c.execute("ALTER TABLE tg_iocs ADD COLUMN ctx TEXT")
        for name, typ in (("channel", "TEXT"), ("posted_at", "TEXT"), ("msg_url", "TEXT"), ("msg_ref", "INTEGER"),
                          ("groups", "TEXT"), ("gkeys", "TEXT")):
            if name not in icols: c.execute("ALTER TABLE tg_iocs ADD COLUMN " + name + " " + typ)
        c.commit()
    except Exception:
        pass
    try:                                      # una sola vez: canales marcados "error" que en realidad tienen mensajes leídos
        if not c.execute("SELECT 1 FROM meta WHERE k='tg_err_fix1'").fetchone():
            c.execute("""UPDATE tg_channels SET status='ok' WHERE status='error' AND (n_messages>0 OR
                         EXISTS(SELECT 1 FROM tg_messages m WHERE m.channel=tg_channels.username))""")
            c.execute("INSERT OR REPLACE INTO meta(k, v) VALUES ('tg_err_fix1', ?)", (now_iso(),))
            c.commit()
    except Exception:
        pass

def db_init():
    c = db_connect()
    c.execute("INSERT OR REPLACE INTO meta(k,v) VALUES (?,?)", ("version", APP_VERSION))
    c.commit(); c.close()

def db_stats(category=None):
    c = db_connect()
    where = "WHERE category=?" if category else ""
    args = (category,) if category else ()
    stats = {"entities": c.execute(f"SELECT COUNT(*) FROM entities {where}", args).fetchone()[0],
             "evidence": c.execute(f"SELECT COUNT(*) FROM evidence {where}", args).fetchone()[0],
             "searches": c.execute(f"SELECT COUNT(*) FROM searches {where}", args).fetchone()[0]}
    c.close(); return stats

def get_or_create_entity(c, name, type_="unknown", description=None, qid=None,
                         country=None, aliases=None, category=MODE_CRIME):
    if not name or not name.strip(): return None
    name = name.strip(); nn = norm_name(name)
    if not nn: return None
    if qid:
        row = c.execute("SELECT id FROM entities WHERE wikidata_qid=?", (qid,)).fetchone()
        if row: return row["id"]
    rows = c.execute("""SELECT id, type FROM entities WHERE name_norm=? AND category=?
                        ORDER BY (type=?) DESC, id""", (nn, category, type_)).fetchall()
    for row in rows:
        # mismo tipo, o uno de los dos es 'unknown' (entidad creada desde una consulta)
        if row["type"] == type_ or row["type"] == "unknown" or type_ == "unknown":
            new_type = type_ if (row["type"] == "unknown" and type_ != "unknown") else row["type"]
            c.execute("""UPDATE entities SET type=?, description=COALESCE(?, description),
                         country=COALESCE(?, country), wikidata_qid=COALESCE(?, wikidata_qid)
                         WHERE id=?""", (new_type, description, country, qid, row["id"]))
            return row["id"]
    row = c.execute("""SELECT a.entity_id FROM aliases a JOIN entities e ON e.id=a.entity_id
                       WHERE a.alias_norm=? AND e.category=?""", (nn, category)).fetchone()
    if row: return row["entity_id"]
    cur = c.execute("""INSERT INTO entities (name, name_norm, type, description, country,
                     wikidata_qid, created_at, category) VALUES (?,?,?,?,?,?,?,?)""",
                    (name, nn, type_, description, country, qid, now_iso(), category))
    eid = cur.lastrowid
    for a in (aliases or []):
        if a and a.strip() and a.strip() != name:
            add_alias(c, eid, a.strip(), "auto")
    return eid

def add_alias(c, eid, alias, source="manual"):
    if not alias or not alias.strip(): return
    an = norm_name(alias)
    if not an: return
    if not c.execute("SELECT id FROM aliases WHERE entity_id=? AND alias_norm=?", (eid, an)).fetchone():
        c.execute("INSERT INTO aliases(entity_id, alias, alias_norm, source) VALUES (?,?,?,?)",
                  (eid, alias.strip(), an, source))

def add_evidence(c, eid, source, url, title, snippet, category=MODE_CRIME):
    if not eid: return
    u = safe_url(url)
    if not u:
        # sin URL válida: clave sintética para no perder evidencias distintas por UNIQUE(url)
        h = hashlib.md5(f"{title}|{snippet}".encode("utf-8", "ignore")).hexdigest()[:16]
        u = f"urn:{source}:{h}"
    c.execute("""INSERT OR IGNORE INTO evidence (entity_id, source, url, title, snippet, seen_at, category)
                 VALUES (?,?,?,?,?,?,?)""",
              (eid, source, u, truncate(title, 400), truncate(snippet, 900), now_iso(), category))

def add_sanction(c, eid, list_name, program, source_url=None, listed_date=None):
    if not eid: return
    if c.execute("""SELECT id FROM sanctions WHERE entity_id=? AND list_name=?
                    AND COALESCE(program,'')=?""", (eid, list_name, program or "")).fetchone():
        return
    c.execute("""INSERT INTO sanctions(entity_id, list_name, program, source_url, listed_date)
                 VALUES (?,?,?,?,?)""", (eid, list_name, program or "", safe_url(source_url), listed_date))

def log_search(c, query, n, category=MODE_CRIME):
    c.execute("INSERT INTO searches(query, ran_at, n_results, category) VALUES (?,?,?,?)",
              (query, now_iso(), n, category))
    return c.execute("SELECT last_insert_rowid()").fetchone()[0]

def save_search_hits(c, search_id, rows):
    """Guarda el snapshot de las entidades devueltas por la búsqueda."""
    if not search_id or not rows: return
    for i, r in enumerate(rows):
        try:
            c.execute("""INSERT INTO search_hits
                (search_id, entity_id, position, n_sources, n_evidence, n_sanctions,
                 dict_score, snapshot_name, snapshot_type, snapshot_desc, snapshot_country)
                VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
                (search_id, int(r.get("id") or 0), i,
                 int(r.get("n_sources") or 0), int(r.get("n_evidence") or 0),
                 int(r.get("n_sanctions") or 0), int(r.get("dict_score") or 0),
                 r.get("name") or "", r.get("type") or "unknown",
                 truncate(r.get("description") or "", 300), r.get("country") or ""))
        except Exception:
            pass

# ==============================================================================
# HISTORIAL — consultas y utilidades (v1.10.0)
# ==============================================================================

def history_list(query=None, mode=None, limit=100, offset=0, only_with_hits=False):
    """Lista las búsquedas registradas, con filtros opcionales."""
    c = db_connect()
    try:
        sql = "SELECT s.id, s.query, s.ran_at, s.n_results, s.category FROM searches s"
        where, args = [], []
        if mode in (MODE_CRIME, MODE_CYBER):
            where.append("s.category=?"); args.append(mode)
        if query:
            where.append("s.query LIKE ?"); args.append(f"%{query}%")
        if only_with_hits:
            where.append("EXISTS (SELECT 1 FROM search_hits h WHERE h.search_id=s.id)")
        if where: sql += " WHERE " + " AND ".join(where)
        sql += " ORDER BY s.id DESC LIMIT ? OFFSET ?"
        args.extend([int(limit), int(offset)])
        return [dict(r) for r in c.execute(sql, tuple(args)).fetchall()]
    finally:
        c.close()

def history_count(query=None, mode=None, only_with_hits=False):
    c = db_connect()
    try:
        sql = "SELECT COUNT(*) FROM searches s"
        where, args = [], []
        if mode in (MODE_CRIME, MODE_CYBER):
            where.append("s.category=?"); args.append(mode)
        if query:
            where.append("s.query LIKE ?"); args.append(f"%{query}%")
        if only_with_hits:
            where.append("EXISTS (SELECT 1 FROM search_hits h WHERE h.search_id=s.id)")
        if where: sql += " WHERE " + " AND ".join(where)
        return c.execute(sql, tuple(args)).fetchone()[0]
    finally:
        c.close()

def history_get(search_id):
    """Devuelve la búsqueda + sus hits (entidades) desde la BD."""
    c = db_connect()
    try:
        s = c.execute("SELECT * FROM searches WHERE id=?", (search_id,)).fetchone()
        if not s: return None
        hits = c.execute("""SELECT * FROM search_hits WHERE search_id=?
                            ORDER BY position ASC, id ASC""", (search_id,)).fetchall()
        out = []
        for h in hits:
            row = dict(h)
            # enriquece con datos actuales de la entidad si sigue existiendo
            e = c.execute("SELECT id, name, type, description, country, category FROM entities WHERE id=?",
                          (row["entity_id"],)).fetchone()
            if e:
                row["entity"] = dict(e)
                row["current"] = True
            else:
                row["entity"] = {
                    "id": row["entity_id"],
                    "name": row.get("snapshot_name") or "",
                    "type": row.get("snapshot_type") or "unknown",
                    "description": row.get("snapshot_desc") or "",
                    "country": row.get("snapshot_country") or "",
                    "category": dict(s).get("category") or MODE_CRIME,
                }
                row["current"] = False
            out.append(row)
        return {"search": dict(s), "hits": out}
    finally:
        c.close()

def history_delete(search_id=None, mode=None, older_than_days=None):
    """Borra búsquedas del historial (y sus hits por CASCADE)."""
    c = db_connect()
    try:
        if search_id is not None:
            c.execute("DELETE FROM search_hits WHERE search_id=?", (search_id,))
            c.execute("DELETE FROM searches WHERE id=?", (search_id,))
            c.commit()
            return c.total_changes
        where, args = [], []
        if mode in (MODE_CRIME, MODE_CYBER):
            where.append("category=?"); args.append(mode)
        if older_than_days is not None:
            cutoff = datetime.now(timezone.utc).timestamp() - older_than_days * 86400
            cutoff_iso = datetime.fromtimestamp(cutoff, timezone.utc).isoformat()
            where.append("ran_at < ?"); args.append(cutoff_iso)
        if not where: return 0
        sql = "SELECT id FROM searches WHERE " + " AND ".join(where)
        ids = [r[0] for r in c.execute(sql, tuple(args)).fetchall()]
        for sid in ids:
            c.execute("DELETE FROM search_hits WHERE search_id=?", (sid,))
        c.execute("DELETE FROM searches WHERE id IN (%s)" % ",".join("?" * len(ids)), tuple(ids)) if ids else None
        c.commit()
        return len(ids)
    finally:
        c.close()

def history_export_json(path):
    path = _safe_export_path(path)
    c = db_connect()
    try:
        searches = [dict(r) for r in c.execute("SELECT * FROM searches ORDER BY id DESC").fetchall()]
        hits = [dict(r) for r in c.execute("SELECT * FROM search_hits ORDER BY search_id DESC, position ASC").fetchall()]
    finally:
        c.close()
    data = {"app": APP_NAME, "version": APP_VERSION, "exported_at": now_iso(),
            "searches": searches, "search_hits": hits}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def history_hits_entities(search_id):
    """Devuelve los IDs de entidad de una búsqueda antigua (para re-agregar)."""
    c = db_connect()
    try:
        return [r[0] for r in c.execute(
            "SELECT entity_id FROM search_hits WHERE search_id=? ORDER BY position", (search_id,)).fetchall()]
    finally:
        c.close()

# ==============================================================================
# DICCIONARIO DE CRACKERS / GRUPOS CYBER
# ==============================================================================
#
# Funciona en tres capas:
#   1. Se intenta cargar desde CRACKER_DICT_PATH (una entrada por línea,
#      separadas por comas también válido). Si existe, se usa ESE.
#   2. Si no existe el archivo, se usa CRACKER_DICT_FALLBACK (el que ya tienes).
#   3. En ambos casos se normaliza y se generan variantes:
#        "DarkStormTeam"  →  ["darkstormteam", "dark storm team", "dark_storm_team",
#                             "darkstorm team", "dark stormteam"]
#
# Uso en el motor (ver search_all / _dict_expand / _dict_score):
#   · Expansión: si la query coincide con alguna entrada del dict, se añaden
#     sus variantes a la lista de queries (con/sin espacio, snake_case...).
#   · Scoring: los resultados que contienen una entrada del dict reciben
#     +score, los que no, quedan neutros. NUNCA se descartan.
# ==============================================================================

CRACKER_DICT_FALLBACK = """
ShinyHunters
ShinyEquationCartel
UNC6783
UNC6040
UNC6780
BreachForums
Breachforumsh
Breachforums_h
AegisMiddleman
FrenchHackers
FrenchHackersChat
KillNet
KillNet_Reservs
KillNet_Mirror
KillNet_Spike
KillNetExchange
WeAreKillNet
WeAreKillnet_Official
WeAreKillnet_Channel
WeAreKillnet_Support
KillNet_Official
KillNet_Team
KillNetddos
NoName05716
NoName057_16
NoName057
nnm05716rus
nnm05716it
nnm05716english
nnm05716_it_version
nn05716chat
nn05716rus
NoName057frvr
NoName05716rus
NoName05716_It_version
DarkStormTeam
DarkStormTeam22
DarkStormTeamChats
DarkStormBackup
DarkStormTeamn
Darkstorm
Dark_Storm_Team
XakNet
XakNet_Team
XakNet_Official
Solntsepek
Beregini
hackberegini
JokerDPR
Joker_DPR
CyberArmyOfRussiaReborn
CyberArmyOfRussia
CyberArmyOfRussia_Reborn
Matryoshka424
Matryoshka_424
FromRussiaWithLove
Zarya
AnonymousSudan
Handala
UserSec
UserSec_Chatt
Usersec
Usersec_Chatt
DDoSia
Ddosia
Legion
ruLegionn
LegionSpacerf
Legionn
RootSec
rootsec
RootSec_P2
RootSec_2
RootSec_Chat
RootSec_Backup
RootSec_Cracked_Softwares
Root_Cod3r
sudoLain
CoupTeam
CoupTeamChat
CoupBoss
PalachPro
PalachPro_TIR
PalachProT
palachpro_ru
russian_palach
OtryadPalachBot
KremlinBR
KREMLINBR
KREMLINBRGROUP
KREMLINBRCHANNEL
kremlmur
Rubin_Group_Russian
Rubinview
Pravoe_dele_rus
WinX_Groups
GhostSecS
Ghostnet_x
GhostSec
AnonGhostIndonesiaforum
AnonGhostIndonesia
AnonOpIran
AnonymousGlobal
TheAnonymousGlobal
Anonymous_Switzerland
AnonymousBotnet
AnonymousRussia
Anonymous_Syria
anonymous_syriaa
Albonian
Albonyan_1
RipperSec
HackingTeam777
WeAreAlfanet_Channel
Vect
PurpleHaze
ShaiHulud
Shai_Hulud
Team_PCP
TeamPCP
PCPcat
PCPCat
DeadCatx3
Dead_Catx_3
ShellForce
PersyPCP
Persy_PCP
PCPJack
CipherForce
CanisterWorm
LunarisSec
Lun4risSec
IamLunarisian
BoatOfLunarisSec
LunarisSecChat
TEAM_R70
TeamR70
Team_R70
TeamR70Official
KillMarket_Official
KillMilk
KillMillk
KillSecurity
USRSC
usrsc_reservs
SpidrX2
YC_Army
YemenCyberArmy
Blackmrkt1337ch
blackmrkt1337ch
ShadowClaw404
ShadowClawZ404
Shadow_Claw_404
X_Tcp
ZxS3xx
ZxS3C
HonistaAPK
MOBTIES
VEDERETANET
KeymousPlus
Keymous_TG
azazel
Azael
HackerAzael
HackerAzazel
AzaelOverload
azaelblood
Travazap7
COMMANDER_FLOOD_OFC
pequenoscasos
destinosdigitais
AnaJak_NX
NIKK_BOSS
EXADOS
EXADOS_KH
EXA_DOS_KH
NXBBSEC
nxbb_sec
NXBBSec
Nexusec
EKIA_DOM
ekia_dom
HOUR_CYBER
SThabnikddos
SEXDAN
sexdanCambodia
AllAlliancePaskoCyberRexor
PaskoCyberRexorr
MangszXploit
Mangsz_Xploit
wickzzoy
Dj_nexusec
Frontbird
ForeignAgentIntel
XSSF_FORUM
XSSF_Forum
xssf_forum
ITARMYOFRUSSIA
ITARMYOFRUSSIANEWS
BEARITARMY
ITArmyOfRussian
fadteam
FADTeam
NOCRYHACKINGTEAM
NoCryHackingTeam
NOCRYSINTONIA
DmitryRansom
DmitryRansomReserva
NeoHitler666
H3C4KEDZ
V0lt4rox
Icarius
Krybit
DarkFeed
BlackSpark
Black_Spark
kat_uza_0
katuza_0
Sp1d3r
ShinySp1d3r
Mhwear100
Mhwear
KromSec
KromCyber
VeDeretaNet
VedereTanet
CyberVolk
CyberVolkArcanum
CyberVolk_V
CyberVolk_V2
BMCorpo
LizardSquad
TheLizardSquad
LizardSquard
GarudaKernelErrorSystem
Garuda_Kernel_Error_System
B4d0kAhay
PimzMods1
BabayoErrorSystem
BabayoErrorSystem1
BabayoErorSyteam
T3am_R70
WeAreTeamR70
exadox
EXA_DOS
Hackers_store0Cyberi1
HackersStore0Cyberi1
Dagger_of_Justice
DaggerOfJustice
PuterPanda
Puter_Panda
ByzantineCazador
Byzantine_Cazador
KaliCartel
ZeroXusee1995
kited80293
Mtdmarolaz
THEanonPR1ZRAKcriminal
Theanonpri1zrakcriminal
Theanonpri1zrak
Darksec_007
darkatarnx
darkstarnx
PutenPanda
GhostNet_X
HackBeregini
AzerbaijaniHackers
armenian_hackers
armeniancode_eng
BlackHitHacker
black_hit_hacker
Hoparner
RuhackersXcrackerschat
RUSSIANHACKERSPLATFORM
DFShoutbox
Super007X
DarkLancer_news
DarkLancer_news2
acetylate
yoshinosa
iKnox0
Zaal_Tp
harmonyxbt
harmonic
leakybotid
leakBotID
harmonyshit
k27dev
dr4k7h
X_Marketing_Website
aptghostidn
masalalunyasecurity
masalalunyasecurirty
ForCloseSystem
SixmeKWogKY1NTk0
tegalcyberteam
tegalcyberteamch
AnonForJustice
SergeyKolyasnikov
warhistoryalconafter
belarusian_silovik
ServerKillersRus
ServerKillers
OdessaSL
Wolves_of_Turan_eng
zpentest_fucknato
Squad303Anonymous
Blackhatsect0rAndDXQRTXX
LinxProdXs404
mu6txR
ownzs3c
owner4cnf
crewstors
BlackDragonSec
BlackDragonSec_2
Team_Ucc
ucc_team
CrackCodes
Crackcodes
Kafir_exploit_db
Kafir_Exploit_DB
Trojan_1337
HackShyen
r0gue77
hind_cyber_ghost
WH04M1Intel
KillBox_Official
MatrixMaps
MatrixORG
blackHat1127
BlackHat1127
SylhetGangSG1
SylhetGang_SG1
QuietSecOfficial
QuietSec_Official
Dr_nexuseccyber
dienet3
VoipSec
ptescalator
WorldOfBotnet
BotnetKingdom
CyberCrewAgain
CyberSorcerers
DrSinaway
GLITCHcracker
DutyFreeForum
SSSO_Official
PeoplesCyberArmy
peoplescyberarm
WizardSec
ChatDDoS
GlobalHackerGroup
DataPremium_SSSO
firmware_fpv
QuantumStellarInitiative
ITundSicherheit
cyberyozh_official
CyberSerp_Official
kittysearchnews
Z_Pentest_Alliance_ru
Cyber_01_HeLL_Gp
YourAnonRoot
Legionspacerf
dstatru0
addlist
D0rGe1st
BlackAxe
Black_Axe
Destructionsquadj
V3lV3tTeam
FinalSolutionsRe
FurryChatSad
anonsurge
Anon_Surgent
silenterrorsystem
konco_e
nullsechackers
Hider_Nex
petrusinformation
WhiteRoseIntel
worldofshellspayment
worldofshells
ord403
falcon_unit
SonsOfAnarchyGrouppp
ZPentestAlliance
ZPentest
Z-Pentest
Z_Pentest_Alliance
ZPentestAllianceRu
TwoNet
DarkEngine
InfrastructureDestructionSquad
Sector16
SECTOR1616
GoldenFalconTeam
Golden_Falcon_Team
Inteid
inteid
BOTeam
BO_Team
UkrainianCyberAlliance
Ukrainian_Cyber_Alliance
HeziRash
Sidewinder
TransparentTribe
Konni
BlindEagle
StealthFalcon
SecretBlizzard
MarbledDust
SeaTurtle
Storm0156
Storm_0156
Warlock
Mimo
Wainscot
Waiscot
ScatteredLAPSUS_Hunters
ScatteredLAPSUS
SLSH
TheCom
CryptoChameleon
CrimsonCollective
Lumma
x0_day
cr2ck4u
Acreed
Rhadamanthys
AbuAliExpress
GonjeshkeDarande
PredatorySparrow
Sharpshooter
APT35
CharmingKitten
MintSandstorm
APT34
OilRig
HelixKitten
HazelSandstorm
PeachSandstorm
APT33
Elfin
RefinedKitten
PioneerKitten
FoxKitten
MagicHound
APT39
Chafer
RemixKitten
CuriousSerpens
Tortoiseshell
ImperialKitten
FerociousKitten
HomeLandJustice
MuddyWater
StaticKitten
MangoSandstorm
Seedworm
TEMP_Zagros
Lyceum
Hexane
APT28
FancyBear
ForestBlizzard
STRONTIUM
Sofacy
PawnStorm
Sednit
TsarTeam
IronTwist
APT29
CozyBear
Nobelium
MidnightBlizzard
UNC2452
SolarWinds
TheDukes
YTTRIUM
BlueKetra
DarkHalo
Sandworm
VoodooBear
IRIDIUM
SeashellBlizzard
Electrum
Telebots
BlackEnergy
Turla
VenomousBear
Waterbug
Secret_Blizzard
Uroburos
Snake
Krypton
APT41
DoubleDragon
Barium
Winnti
WickedPanda
BrassTyphoon
EarthBaku
RedKelpie
APT40
Leviathan
TEMP.Periscope
TEMP_Jumper
BronzeMohawk
Gingham
APT31
Zirconium
JudgementPanda
Zinc
APT30
LotusBlazer
APT32
OceanLotus
CanvasCyclone
SeaLotus
APT10
StonePanda
MenuPass
Potassium
Cicada
BronzeRiverside
ChessMaster
APT3
GothicPanda
UPSTeam
Buckeye
APT1
CommentCrew
BrownFox
APT19
Codoso
C0d0so0
Sunshop
DeepPanda
APT18
DynamitePanda
TG_0416
Shell_Crew
APT17
HiddenCobra
DeputyDog
APT16
SVCMONDR
EMISSARY_PANDA
APT14
APT15
Ke3chang
Mirage
VixenPanda
NICKEL
APT12
IXESHE
DynCalc
NumberedPanda
DarkSeoul
APT5
Manganese
KeyholePanda
MulberryLeaf
APT6
MoonlightMaze
APT7
APT8
APT9
Lazarus
Kimsuky
VelvetChollima
BlackBanshee
EmeraldSleet
Thallium
Andariel
SilentChollima
OnyxSleet
PLUTONIUM
Bluenoroff
StardustChollima
SapphireSleet
APT38
APT37
Reaper
ScarCruft
Group123
RicochetChollima
InkySleet
APT43
VoltTyphoon
VanguardPanda
SaltTyphoon
FlaxTyphoon
CharcoalTyphoon
WalnutTyphoon
VelvetTyphoon
SpicedTyphoon
StrawberryTyphoon
CinnamonTyphoon
PeachTyphoon
GraniteTyphoon
FrostyNeighbor
WaterCurupira
Tomiris
Emotet
MummySpider
Heodo
Mealybug
TrickBot
WizardSpider
TheTrickster
TrickbotGang
QakBot
QBot
Pinkslipbot
Quakbot
IcedID
BokBot
IceID
BazarLoader
Bazarloader
Team9
BumbleBee
Bumblebee
Pikabot
PikaBot
Latrodectus
LatrodectusLoader
CobaltStrike
Cobalt_Strike
Mirai
MiraiBotnet
RedLineStealer
RedLine_Stealer
RaccoonStealer
Raccoon_Stealer
AgentTesla
Agent_Tesla
AsyncRAT
Async_RAT
LockBit
LockBitGang
LockBit3
LockBit_Black
BlackBasta
Black_Basta
REvil
Sodinokibi
REvilGang
Conti
ContiGang
DarkSide
Dark_Side
BlackCat
ALPHV
BlackCatGang
Cl0p
Clop
Cl0pGang
Hive
HiveLeaks
Royal
RoyalRansom
Akira
AkiraGang
AkiraRansom
RansomHub
Ransom_Hub
Play
PlayCrypt
PlayRansom
Medusa
MedusaGang
MedusaLocker
Qilin
Agenda
QilinGang
HuntersInternational
Hunters_International
Rhysida
RhysidaGang
Cactus
CactusGang
Babuk
BabukLocker
Maze
MazeGang
RagnarLocker
Ragnar_Locker
Avaddon
AvaddonGang
Egregor
EgregorGang
Netwalker
Mailto
NetwalkerGang
DoppelPaymer
DoppelPaymerGang
Ryuk
RyukGang
Snatch
SnatchGang
BlackMatter
Black_Matter
RansomEXX
RansomEXXGang
MountLocker
Mount_Locker
Pysa
Mespinoza
Nefilim
NefilimGang
Cuba
CubaRansom
ViceSociety
Vice_Society
Karakurt
KarakurtTeam
KarakurtGang
BlackByte
Black_Byte
Quantum
QuantumGang
Hades
HadesGang
PYSA
AvosLocker
Avos_Locker
BlackKingdom
Black_Kingdom
HelloKitty
Hello_Kitty
Rook
RookGang
NightSky
Night_Sky
Cheers
CheersGang
BlackBastaGang
CubaGang
Lorenz
LorenzGang
Suncrypt
SunCryptGang
Ragnarok
RagnarokGang
Pandora
PandoraGang
Diavol
DiavolGang
Grief
GriefGang
GandCrab
GandCrabGang
SamSam
SamSamGang
Dharma
DharmaGang
Phobos
PhobosGang
Mallox
MalloxGang
TargetCompany
Target_Company
8Base
8_Base
NoEscape
No_Escape
MalasLocker
Malas_Locker
MoneyMessage
Money_Message
DarkPower
Dark_Power
Rancoz
RancozGang
Trigona
TrigonaGang
Enemy
EnemyGang
Knight
KnightGang
Cyclops
BlackSuit
Black_Suit
LostTrust
Lost_Trust
Hunters
Meow
MeowGang
Rorschach
RorschachGang
DarkRace
Dark_Race
Beamed
BeamedGang
Stormous
StormousGang
Anubis
AnubisGang
Apos
AposGang
BlackSuitGang
Cloak
CloakGang
Interlock
InterlockGang
Fog
FogGang
Helldown
HelldownGang
Sarcoma
SarcomaGang
KillSec
Kill_Sec
RansomHubGang
ElDorado
El_Dorado
Embargo
EmbargoGang
SpaceBears
Space_Bears
Cicada3301
Cicada_3301
FunkSec
Funk_Sec
DragonForce
Dragon_Force
VanHelsing
Van_Helsing
WeThong
We_Thong
Sinobi
SinobiGang
BlackLock
Black_Lock
ScatteredSpider
Scattered_Spider
ScatteredLapsusHunters
ScatteredLapsus
Lapsus
LapsusGang
LAPSUS_Group
Shiny_Hunters
ShinyHuntersGang
ShinyHunte_rs
ShinyHunterCorp
Shinycorp
shinyhunte_rs
shinyhuntersco
ShinyHunters1channel
MuddledLibra
OctoTempest
0ktapus
UNC3944
Storm_0871
Storm_1020
SilentLibrarian
JadeSleet
TA_RF
Storm_0281
Storm_0781
UNC5221
Storm_1151
Storm_0460
Storm_0670
TA_505
TA_453
TA_542
TA_551
TA_577
TA_581
TA_582
TA_584
TA_866
TA_2540
TA_2541
TA_2752
TA_2753
TA_2754
Storm_0325
Storm_0387
Storm_0401
Storm_0455
Storm_0511
Storm_0536
Storm_0537
Storm_0538
Storm_0563
Storm_0586
Storm_0643
Storm_0658
Storm_0697
Storm_0715
Storm_0749
Storm_0779
Storm_0865
Storm_0886
Storm_0902
Storm_0917
Storm_0948
Storm_0954
Storm_0973
Storm_0977
Storm_0986
Storm_0987
Storm_0999
APT36
Carbanak_Anunak
DarkHotel
OSINTHUNTERr
ShinyHuntCorp
lunarisS3C
lunarissecchat
shinuhunters
UNC6040prt2
frenchhackerstchat
fbi_breachforums
aegismiddleman
shinyhunter_rs
breachforums_h
"""

def _load_cracker_dict_raw() -> str:
    """Lee el diccionario desde archivo externo si existe; si no, usa el fallback."""
    try:
        if os.path.exists(CRACKER_DICT_PATH):
            with open(CRACKER_DICT_PATH, "r", encoding="utf-8", errors="replace") as f:
                raw = f.read()
            if raw.strip():
                return raw
    except Exception:
        pass
    return CRACKER_DICT_FALLBACK

def _clean_cracker_dict(raw: str) -> list:
    """
    Limpia la lista de nombres:
      · Separa por líneas y comas.
      · Quita URLs (https://t.me/...), IDs de canal (+CESO...), hashes largos.
      · Quita números sueltos y secuencias tipo APT1..APT43 genéricas sin alias.
      · Normaliza espacios y quita duplicados (case-insensitive).
    """
    out, seen = [], set()
    for chunk in re.split(r"[\n,]+", raw):
        s = chunk.strip()
        if not s: continue
        if re.match(r"^https?://", s, re.I): continue
        if s.startswith("+") and len(s) > 6: continue
        if re.fullmatch(r"[A-Za-z0-9_\-]{20,}", s) and not re.search(r"[A-Z][a-z]", s):
            if re.fullmatch(r"[0-9a-fA-F]{16,}", s): continue
        if re.fullmatch(r"\d+", s): continue
        s = s.strip('"\'“”‘’')
        s = re.sub(r"\s+", " ", s).strip()
        if not s or len(s) < 3: continue
        if re.fullmatch(r"APT\s*\d+", s, re.I):
            continue
        key = s.lower()
        if key in seen: continue
        seen.add(key); out.append(s)
    return out

def _name_variants(name: str) -> list:
    """
    Genera variantes de un nombre de grupo:
      · original
      · todo junto (sin espacios)
      · snake_case
      · CamelCase (si está separado por espacios)
      · con espacios (si está todo junto)
      · minúsculas
    Devuelve variantes únicas y no triviales.
    """
    if not name: return []
    base = re.sub(r"[_\-]+", " ", name).strip()
    base = re.sub(r"\s+", " ", base)
    parts = base.split()
    variants = {name, name.lower(), name.upper()}
    if len(parts) > 1:
        variants.add("".join(parts))
        variants.add("_".join(parts))
        variants.add(" ".join(parts))
        variants.add(parts[0] + "".join(p.title() for p in parts[1:]))
        variants.add("".join(p.title() for p in parts))
        variants.add("-".join(parts))
    else:
        s = parts[0]
        split_camel = re.sub(r'(?<!^)(?=[A-Z][a-z])', ' ', s)
        split_camel = re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', split_camel)
        if split_camel != s:
            variants.add(split_camel)
            variants.add(split_camel.lower())
            variants.add("_".join(split_camel.lower().split()))
        split_digit = re.sub(r'(?<=\D)(?=\d)|(?<=\d)(?=\D)', ' ', s)
        if split_digit != s:
            variants.add(split_digit)
            variants.add(split_digit.lower())
    out, seen = [], set()
    for v in variants:
        v = re.sub(r"\s+", " ", v).strip()
        if len(v) < 3: continue
        k = v.lower().replace(" ", "").replace("_", "").replace("-", "")
        if k in seen: continue
        seen.add(k); out.append(v)
    return out

_CRACKER_NAMES: list = []
_CRACKER_LOOKUP: dict = {}

def _ensure_cracker_dict():
    global _CRACKER_NAMES, _CRACKER_LOOKUP
    if _CRACKER_NAMES: return
    raw = _load_cracker_dict_raw()
    names = _clean_cracker_dict(raw)
    _CRACKER_NAMES = names
    lookup = {}
    for n in names:
        key = n.lower()
        if key not in lookup:
            lookup[key] = _name_variants(n)
        key2 = re.sub(r"[\s_\-\.]", "", key)
        if key2 and key2 not in lookup:
            lookup[key2] = _name_variants(n)
    _CRACKER_LOOKUP = lookup

def cracker_dict_expand(query: str) -> list:
    _ensure_cracker_dict()
    if not query: return []
    q = query.strip().lower()
    q_ns = re.sub(r"[\s_\-\.]", "", q)
    variants = []
    for k in (q, q_ns):
        if k in _CRACKER_LOOKUP:
            variants.extend(_CRACKER_LOOKUP[k])
    out, seen = [], set()
    for v in variants:
        k = v.lower()
        if k == q or k in seen: continue
        seen.add(k); out.append(v)
    return out

def cracker_dict_score(text: str) -> int:
    _ensure_cracker_dict()
    if not text or not _CRACKER_NAMES: return 0
    t = " " + norm_name(text) + " "
    score = 0
    for name in _CRACKER_NAMES:
        nn = norm_name(name)
        if not nn: continue
        if word_in(nn, t):
            score += 1
            if score >= 3: break
            continue
        nn_ns = nn.replace(" ", "")
        if len(nn_ns) >= 6:
            pat = r"(?<!\w)" + r"\s*".join(map(re.escape, nn_ns)) + r"(?!\w)"
            if re.search(pat, t):
                score += 1
                if score >= 3: break
    return score

def cracker_dict_stats() -> dict:
    _ensure_cracker_dict()
    return {"names": len(_CRACKER_NAMES), "entries": len(_CRACKER_LOOKUP),
            "path": CRACKER_DICT_PATH, "loaded_from": "file" if os.path.exists(CRACKER_DICT_PATH) else "fallback"}

# ==============================================================================
# TIPOS CYBER + COLORES (v1.10.1)
# ==============================================================================
# Cada entidad del modo CYBER se clasifica en un tipo y recibe SIEMPRE el mismo
# color en terminal y panel web:
#   grupos (violeta) · ransomware (rojo) · malware (naranja) · botnets (cian)
#   ddos (amarillo) · campañas (verde) · otros (gris)
# Prioridad: 1) nombre conocido (semillas)  2) palabras clave en nombre/descripción
#            3) fuente de la evidencia      4) "otros".
# Solo se usa para MOSTRAR: no cambia la base de datos.
# ==============================================================================

C.ORG = "\033[38;5;208m"

CYBER_KINDS = {
    "grupos":     {"label": "Grupos / APT", "color": "#a78bfa", "ansi": C.MAG},
    "ransomware": {"label": "Ransomware",   "color": "#ef4444", "ansi": C.RED},
    "malware":    {"label": "Malware",      "color": "#fb923c", "ansi": C.ORG},
    "botnets":    {"label": "Botnets",      "color": "#22d3ee", "ansi": C.CYN},
    "ddos":       {"label": "DDoS",         "color": "#facc15", "ansi": C.YEL},
    "campanas":   {"label": "Campañas",     "color": "#34d399", "ansi": C.GRN},
    "otros":      {"label": "Otros",        "color": "#94a3b8", "ansi": C.D},
}

_KIND_SEED_NAMES = {
    "ddos": ["DDoSia", "Project DDoSia", "LOIC", "HOIC", "Slowloris", "Memcached DDoS"],
    "ransomware": [
        "LockBit", "LockBit 3.0", "LockBit Black", "REvil", "Sodinokibi", "Conti", "DarkSide",
        "BlackCat", "ALPHV", "Cl0p", "Clop", "Hive", "Black Basta", "Royal", "Akira",
        "RansomHub", "Play", "Medusa", "MedusaLocker", "Qilin", "Agenda", "Hunters International",
        "Rhysida", "Cactus", "Babuk", "Maze", "Ragnar Locker", "Avaddon", "Egregor", "Netwalker",
        "DoppelPaymer", "Ryuk", "Snatch", "BlackMatter", "RansomEXX", "Mount Locker", "Pysa",
        "Mespinoza", "Nefilim", "Cuba", "Vice Society", "Karakurt", "BlackByte", "Quantum",
        "Hades", "AvosLocker", "Black Kingdom", "Hello Kitty", "Rook", "Night Sky", "Lorenz",
        "Suncrypt", "Ragnarok", "Pandora", "Diavol", "Grief", "GandCrab", "SamSam", "Dharma",
        "Phobos", "Mallox", "Target Company", "8Base", "NoEscape", "Malas Locker",
        "Money Message", "Dark Power", "Rancoz", "Trigona", "BlackSuit", "Lost Trust", "Meow",
        "Rorschach", "Dark Race", "Stormous", "Anubis", "Cloak", "Interlock", "Fog", "Helldown",
        "Sarcoma", "El Dorado", "Embargo", "Space Bears", "FunkSec", "DragonForce",
        "Van Helsing", "Sinobi", "Black Lock", "Lynx", "Everest", "Cicada3301", "KillSec",
        "Dmitry Ransom", "WannaCry",
    ],
    "malware": [
        "Cobalt Strike", "AgentTesla", "Agent Tesla", "RedLine Stealer", "RedLine",
        "Raccoon Stealer", "AsyncRAT", "IcedID", "BazarLoader", "BumbleBee", "Pikabot",
        "Latrodectus", "Lumma", "Rhadamanthys", "Acreed", "Dridex", "Formbook", "njRAT",
        "Remcos", "SystemBC", "Vidar", "Snake Keylogger", "Raspberry Robin", "Bokbot",
        "Carbanak", "BlackEnergy", "Uroburos", "NotPetya", "Stuxnet",
    ],
    "botnets": [
        "Mirai", "Mozi", "Gafgyt", "Bashlite", "Necurs", "Gameover Zeus", "Zeus", "Emotet",
        "TrickBot", "QakBot", "Qbot", "Kraken", "Sality", "Conficker", "Andromeda",
        "Meris", "Mantis", "Hajime", "Bagle", "Cutwail",
    ],
    "campanas": [
        "SolarWinds", "Sunburst", "Log4Shell", "ProxyLogon", "ProxyShell", "Colonial Pipeline",
        "Kaseya", "MOVEit", "3CX Supply Chain", "3CX", "Citrix Bleed", "Heartbleed",
        "EternalBlue", "Operation Aurora", "Shamoon", "Equifax breach", "Target breach",
        "SolarWinds supply chain attack", "Operation Triangulation", "Operation Cloud Hopper",
    ],
    "grupos": [
        "Lazarus Group", "Lazarus", "APT28", "Fancy Bear", "Cozy Bear", "APT29", "APT41",
        "Sandworm", "Kimsuky", "Charming Kitten", "OceanLotus", "APT10", "Turla",
        "Volt Typhoon", "Salt Typhoon", "Midnight Blizzard", "Forest Blizzard", "Nobelium",
        "Andariel", "Bluenoroff", "MuddyWater", "OilRig", "Gamaredon", "Equation Group",
        "Winnti", "Ke3chang", "Sidewinder", "Transparent Tribe", "Scattered Spider",
        "ShinyHunters", "LAPSUS$", "Lapsus", "KillNet", "NoName057(16)", "NoName05716",
        "DarkStorm Team", "XakNet", "Solntsepek", "Beregini", "Joker DPR",
        "CyberArmyofRussia_Reborn", "Cyber Army of Russia", "Matryoshka 424",
        "FromRussiaWithLove", "Zarya", "Anonymous Sudan", "Handala", "UserSec", "GhostSec",
        "Anonymous", "Lizard Squad", "CyberVolk", "RipperSec", "Predatory Sparrow",
        "APT1", "APT3", "APT5", "APT10", "APT12", "APT17", "APT18", "APT19", "APT30",
        "APT31", "APT32", "APT33", "APT34", "APT35", "APT36", "APT37", "APT38", "APT39",
        "APT40", "APT43",
    ],
}

_KIND_EXACT = {}
_KIND_LONG = []

def _ensure_kind_seeds():
    if _KIND_EXACT: return
    for kind, names in _KIND_SEED_NAMES.items():
        for n in names:
            nn = norm_name(n)
            sq = nn.replace(" ", "")
            if not sq: continue
            _KIND_EXACT.setdefault(sq, kind)
            if len(sq) >= 6:
                _KIND_LONG.append((nn, kind))
    _KIND_LONG.sort(key=lambda x: -len(x[0]))

_KIND_RULES = [
    ("ransomware", re.compile(r"ransom")),
    ("ddos", re.compile(r"\bddos|denial[- ]of[- ]service|\bbooter|\bstresser")),
    ("botnets", re.compile(r"\bbotnet|\bc2\b|command[- ]and[- ]control")),
    ("campanas", re.compile(r"\bcve-\d|supply[- ]chain|zero[- ]day|vulnerabilit")),
    ("malware", re.compile(r"malware|trojan|stealer|\bloader\b|backdoor|\brat\b|spyware|\bworm\b|keylogger|rootkit|\bdropper\b|\bimplant")),
    ("grupos", re.compile(r"\bapt\s?\d+|\bapt\b|threat actor|hacktivis|hacker group|hacking group|threat group|intrusion set|cybercrime group|\bgang\b|\bcollective\b|state[- ]sponsored|\bhackers?\b")),
]

_SOURCE_KIND = {
    "cyber_ransomware": "ransomware", "cyber_ransomwatch": "ransomware",
    "cyber_ransomlook": "ransomware", "cyber_feodo": "botnets",
    "cyber_urlhaus": "malware", "cyber_cisa": "campanas",
}

def classify_cyber(name, description="", sources=None):
    """Devuelve el tipo cyber de una entidad: grupos/ransomware/malware/botnets/ddos/campanas/otros."""
    nm = name or ""
    head = nm.split("→")[0].strip()
    nn = norm_name(head)
    if not nn and not description: return "otros"
    _ensure_kind_seeds()
    sq = nn.replace(" ", "")
    if sq in _KIND_EXACT: return _KIND_EXACT[sq]
    for seed, kind in _KIND_LONG:
        if word_in(seed, nn): return kind
    t_name = strip_accents(nm).lower()
    t_desc = strip_accents(description or "").lower()
    scores = {}
    for kind, rx in _KIND_RULES:
        s = 3 * len(rx.findall(t_name)) + len(rx.findall(t_desc))
        if s: scores[kind] = s
    if scores:
        best = max(scores.values())
        for kind, _rx in _KIND_RULES:          # desempate por orden de prioridad
            if scores.get(kind) == best: return kind
    if sources:
        votes = Counter(_SOURCE_KIND[s] for s in sources if s in _SOURCE_KIND)
        if votes: return votes.most_common(1)[0][0]
    return "otros"

def annotate_cyber_kinds(rows):
    """Añade r['kind'] a las filas (dict con id/name/description/category) del modo cyber."""
    rows = [r for r in (rows or []) if r and r.get("category") == MODE_CYBER and r.get("id")]
    if not rows: return
    srcs = {}
    c = db_connect()
    try:
        ids = [int(r["id"]) for r in rows]
        for i in range(0, len(ids), 500):
            chunk = ids[i:i + 500]
            q = ",".join("?" * len(chunk))
            for er in c.execute(f"SELECT DISTINCT entity_id, source FROM evidence WHERE entity_id IN ({q})", chunk):
                srcs.setdefault(er[0], set()).add(er[1])
    finally:
        c.close()
    for r in rows:
        r["kind"] = classify_cyber(r.get("name"), r.get("description"), srcs.get(int(r["id"])))

def cyber_kinds_distribution():
    """Cuenta de entidades cyber por tipo (para el gráfico del panel)."""
    c = db_connect()
    try:
        ents = c.execute("SELECT id, name, description FROM entities WHERE category=?", (MODE_CYBER,)).fetchall()
        srcs = {}
        for er in c.execute("SELECT DISTINCT entity_id, source FROM evidence WHERE category=?", (MODE_CYBER,)):
            srcs.setdefault(er[0], set()).add(er[1])
    finally:
        c.close()
    cnt = Counter(classify_cyber(e["name"], e["description"], srcs.get(e["id"])) for e in ents)
    return {k: cnt[k] for k in CYBER_KINDS if cnt.get(k)}

def kind_css(kind):
    return f" k-{kind}" if kind in CYBER_KINDS else ""

def kind_tag_html(kind):
    if kind not in CYBER_KINDS: return ""
    return f'<span class="tag k-{kind}">{html.escape(CYBER_KINDS[kind]["label"])}</span> '

def cyber_legend_html(counts=None):
    counts = counts or {}
    chips = []
    for k, meta in CYBER_KINDS.items():
        if k == "otros" and not counts.get("otros"): continue
        n = counts.get(k)
        extra = f" · {int(n)}" if n else ""
        chips.append(f'<span class="kind-chip k-{k}"><span class="dot"></span>'
                     f'{html.escape(meta["label"])}{extra}</span>')
    return '<div class="kind-legend">' + "".join(chips) + '</div>'

def kind_cprint(kind):
    if kind in CYBER_KINDS:
        m = CYBER_KINDS[kind]
        cprint(f"[{m['label']}] ", color=m["ansi"], bold=True, end="")

def print_kind_legend(counts=None):
    counts = counts or {}
    line = "  "
    for k, m in CYBER_KINDS.items():
        if k == "otros" and not counts.get("otros"): continue
        n = counts.get(k)
        line += f"{m['ansi']}■{C.R} {m['label']}{' ' + str(n) if n else ''}   "
    print(line)

# ==============================================================================
# TELEGRAM PASIVO + HISTORIA DE GRUPOS (v1.11.0)
# ==============================================================================
# · Lectura PASIVA de canales PÚBLICOS vía la vista web t.me/s/<canal>.
#   Sin cuenta, sin unirse, sin escribir. Los enlaces privados (t.me/+...) NO se leen.
# · Va despacio (pausas aleatorias y pocos hilos) para no sobrecargar nada.
# · Todo se guarda en tablas tg_* nuevas. Las tablas anteriores no se tocan.
# · Los datos de Andrómeda (ANDROMEDA_DIR) solo se LEEN, nunca se modifican.
# ==============================================================================

def _resolve_tg_path(p):
    """Ruta relativa: primero la carpeta actual; si no existe allí, junto al programa."""
    try:
        if os.path.isabs(p) or os.path.exists(p): return p
        alt = os.path.join(os.path.dirname(os.path.abspath(__file__)), p)
        return alt if os.path.exists(alt) else p
    except Exception:
        return p

TG_CHANNELS_PATH = _resolve_tg_path(os.environ.get("OSINT_TG_CHANNELS", "tg_channels.txt"))
ANDROMEDA_DIR = os.environ.get("ANDROMEDA_DIR", "datos")
TG_HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0",
    "Accept": "text/html,application/xhtml+xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9,es;q=0.8,ru;q=0.7",
}
_TG_USER_RX = re.compile(r"^[A-Za-z][A-Za-z0-9_]{3,31}$")

TG_CHANNELS_BUILTIN = [
    'ShinyEquationCartel', 'UNC6783', 'fbi_breachforums', 'aegismiddleman', 'shinyhunte_rs',
    'Breachforumsh', 'UNC6040prt2', 'ShinyHunters1channel', 'frenchhackerstchat', 'shinyhuntersco',
    'ShinyHunterCorp', 'eshinuhunters', 'russkiy_opolchenec', 'ruLegionn', 'inteid', 'Zpentestalliance',
    'nn05716chat', 'SECTOR1616', 'privetotof222', 'privetOTof223', 'killnet_reservs', 'killnet_mirror',
    'killnet_spike', 'killnetexchange', 'DarkStormTeams', 'DarkStormBackup', 'darkstormchat',
    'nnm05716rus', 'noname05716_It_version', 'CyberArmyofRussia_Reborn', 'rootsec_p2', 'CoupBoss',
    'channelzippay', '+CESO0gXSBrlxYjQy', 'nnm057it', '+4qglptsCj104MWVi', 'rubin_group_russian',
    'Pravoe_dele_rus', 'WinX_Groups', '+upMrl_fs100wMjUx', '+C1iV6r9QDEljZTli', 'kremlmur',
    'PalachPro_TIR', 'Rubinview', 'Stalinhead', 'anonopiran', 'GhostSecS', 'RaidBin', 'raidbiinchat',
    'CyberAttackArchive', 'hayxhacker', 'xvdpx1', 'armenian_hackers', 'black_hit_hacker', 'hoparner',
    'ruhackersXcrackerschat', 'RUSSIANHACKERSPLATFORM', 'xssf_forum', 'ekia_dom', 'pcecddosteam2026',
    'Z3r0s3ccnx', 'DFShoutbox', 'Super007X', 'DarkLancer_news', 'DarkLancer_news2', 'acetylate',
    'yoshinosa', 'iKnox0', '+ChZDUZ4A6Uo4ODFk', '+8caNidSqXy4yYWJh', '+XcoFVIamn1gxYzRl',
    '+eUt1aGNjFbU5N2Nk', 'Zaal_Tp', 'EXA_DOS_KH', 'harmonyxbt', 'leakybotid', 'harmonyshit', 'k27dev',
    'dr4k7h', 'X_Marketing_Website', 'aptghostidn', 'masalalunyasecurirty', 'ForCloseSystem',
    'SixmeKWogKY1NTk0', 'tegalcyberteam', 'tegalcyberteamch', 'PaskoCyberRexorr',
    'AnonGhostIndonesiaforum', 'cybersecunity', 'boe_00', 'AGLegends', 'MrS0ul_Official', 'D3W4TABL4CKH4T',
    'NeuraSCTB', 'W403Xyz', 'JPH777', 'no4tcyb3r', 'UTD_TIME', 'thaiisgodalert', 'blueshadow67',
    'who0is0whoare', 'PhiserXman', 'darknet_cyber_force_bd', 'HASIB_FREE_INTERNET', 'CinCauGhast405',
    'HARSHIT_XDD', 'THE_TITANIUM_ARMY', 'piyushpp1', 'TheLizardSquard', 'sexdanCambodia', 'nxbb_sec',
    'infokhmersec', 'ucc_team', 'Crackcodes', 'kafir_exploit_db', 'ukr_leaks_esp', 'masalalunyasecurity',
    'LidaBroker', '+6J1_08U1AqQzYjU9', 'testimarketflaz', '+AjrB5Mbm6nw2ZGNI', 'leakbotid',
    '+8q4kzFlkrGYzZmQ1', 'cy8ern4ti0n_channel_real', 'sateliterojo', 'surf_noise_sp', 'ucranialiberacion',
    'ucraniando', 'infodefSPAIN', 'ophiucu', 'musicarusaesp', 'darkstarnx', 'kromcyber', 'z_arhiv',
    'ghostsell666', 'digitalsghost', 'digitalghost666', 'TEAM_SHADOW1', 'AnonForJustice',
    '+-GB5vTXpUCs3Y2Q0', 'SergeyKolyasnikov', 'warhistoryalconafter', 'belarusian_silovik',
    'ServerKillersRus', 'OdessaSL', 'Wolves_of_Turan_eng', 'zpentest_fucknato', '+LE5wPXdJ2644ZWUx',
    'Squad303Anonymous', 'CyberVolkArcanum', 'Blackhatsect0rAndDXQRTXX', 'TheAnonymousGlobal',
    'LinxProdXs404', 'mu6txR', 'anonymous_syriaa', 'ownzs3c', 'owner4cnf', 'crewstors',
    '+buPGileMe3pmNDMx', 'h3c4kedzhacker503', 'Travazap7', 'COMMANDER_FLOOD_OFC', 'pequenoscasos',
    'destinosdigitais', 'BlackDragonSec_2', 'Team_Ucc', 'CrackCodes', 'Kafir_exploit_db',
    '+fs9wEinwDTJkNTFI', 'Trojan_1337', 'HackShyen', 'r0gue77', 'hind_cyber_ghost', 'WH04M1Intel',
    'rootsec_chat', 'KILLNETddos', 'Root_Cod3r', 'Rootsec_2', 'rootsec_Cracked_Softwares',
    'Rootsec_backup', 'sudoLain', 'WeAreKillnet_Support', 'KillBox_Official', 'MatrixMaps',
    '+tccUBejgsbA0OTVK', 'blackHat1127', '+ZIJTBBMlqSgxNmM1', 'Albonyan_1', 'FoodHackingChannel',
    '+GB5vTXpUCs3Y2Q0', 'SylhetGangSG1', '+FYwfan736cg3Y2E0', 'Icarius', 'Krybit', 'DarkFeed',
    'LunarisSec', 'IamLunarisian', 'katuza_0', 'T3am_R70', 'Team_R70', 'TeamR70', 'DeadCatx3', 'PCPJack',
    'ShadowClaw404', 'HackingTeam777', 'azazel', 'Azael', 'HackerAzael', 'hackerazazel', 'AzaelOverload',
    'azaelblood', 'WeAreTeamR70', 'TEAM_R70', 'Shai-Hulud', 'SupplyChainAttack', 'CloudWorm',
    'React2Shell', 'CVE-2025-55182', 'TruffleHog', 'WannaCry', 'RamsomHub', 'Medusa', 'PlayCrypt', 'Conti',
    'Rhysida', 'CryptoLocker', 'Akira', 'CI0P', 'PurpleHaze', 'APT30', 'APT36', 'DarkHotel', 'APT1',
    'APT31', 'LIZARSQUAD', 'APT33', 'АльфаНет', 'filtración', 'KillMilk', 'ShinySp1d3r', 'KromSec',
    'AntiSec', 'Databreach', 'USDT', 'TRC20', 'peoplescyberarm', 'nnm05716_it_version', 'anonsurge',
    'Anon_Surgent', 'user_sec', 'APT2', 'APT3', 'APT4', 'APT5', 'APT6', 'APT7', 'APT8', 'APT9', 'APT10',
    'APT11', 'APT12', 'APT13', 'APT14', 'APT15', 'APT16', 'APT17', 'APT18', 'APT19', 'APT20', 'APT21',
    'APT22', 'APT23', 'APT24', 'APT25', 'APT26', 'APT27', 'APT32', 'APT34', 'APT35', 'APT38', 'APT39',
    'APT40', 'APT41', 'APT43', 'Qilin', 'KillSecurity', 'IncRansom', 'Play', 'Clop', 'Cl0P', 'Chaos',
    'Genesis', 'Fog', 'Frag', 'BlackSuit', 'Oapt', 'Sidewinder', 'TransparentTribe', 'Konni', 'BlindEagle',
    'StealthFalcon', 'Storm-0156', 'Warlock', 'Mimo', 'Wainscot', 'Waiscot', 'SLSH', 'CryptoChameleon',
    'Lumma', 'Acreed', 'Rhadamanthys', 'usersec_chatt', 'QuietSecOfficial', '+RP4mVDinXAE1NWY0',
    '+MqqyLwlcPRmMTHi', '+u2hwEiry5lVjMWE0', 'Dr_nexuseccyber', 'darkatarnx', 'mmu6txR', 'dienet3',
    'GarudaKernelErrorSystem', 'UhbYaN0pmjpmYTE1', 'B4d0kAhay', 'PimzMods1', 'BabayoErrorSystem1',
    'Ghostnet_x', 'wickzzoy', 'russian_palach', 'OtryadPalachBot', 'frontbird', 'ForeignAgentIntel',
    'AJPEZzhcjRo5NDE6', 'XSSF_FORUM', 'ITARMYOFRUSSIANEWS', 'KREMINBR', 'DmitryRansomReserva',
    'NOCRYHACKINGTEAM', 'NOCRYSINTONIA', 'KREMLINBRGROUP', 'KREMLINBRCHANNEL', 'KREMLINBR', 'PalachProT',
    'palachpro_ru', '+73G0NFOrfT03ZTFh', '+2jyxnzYCnMQxYjQ9', '+bdKZYnBRddU0MWE8', 'NoCryHackingTeam',
    'We_Are_HEC4KEDZ', 'zaherinfinity', '764 Infierno', 'NeoHitler666', 'H3C4KEDZ', 'V0lt4rox',
    'noname05716rus', '+upiP2CDrdjWZhNDhh', '+mpAn0qMJTZZkYTYy', '+SaW6kM8EKIA4NmFh', 'noname057frvr',
    'Lun4risSec', '+ZZPq9q7gblVkMTly', 'BoatOfLunarisSec', 'AnaJak_NX', 'NIKK_BOSS', 'EXADOS', 'NXBBSEC',
    'Nexusec', 'EKIA_DOM', 'ZxS3C', 'HOUR_CYBER', 'Sthabnikddos', 'SEXDAN', 'allalliancePaskoCyberRexor',
    'MangszXploit', 'paskocyberrexorr', 'usrsc_reservs', 'SpidrX2', '+rf1n2gxSPRM0NjE0', 'T3am_70',
    'Hackers_E', 'honistaapk', 'TeamBdCyberNinja_tbcn', 'YemenCyberArmy', 'YC_Army', '+ZIJTBBMIqSgxNmM1',
    'z_bl4cx_h4t_id', 'blackmrkt1337ch', 'CyberAttackAechive', 'sharp33377', 'ZxS3xx',
    'Cyber_Dark_Echo_V2', 'n0ti5_sec', '+uiP2CDrjWZhBDhh', 'lunar0xx', 'armeniancode_eng',
    'ShadowClawZ404', 'x_tcp', '+-GBvTXpUCs3Y2Q0', 'RipperSec', 'Keymous+', 'Z-Pentest', 'TwoNet',
    'ShellForce', 'PersyPCP', 'CipherForce', 'CanisterWorm', 'Inteid', 'Spid3rCrypt', 'KillMillk',
    'x0_day', 'cr2ck4u', 'xDgohp', 'darkstormteamchats', 'Darkstormteam22', 'QuantumStellarInitiative',
    'ITundSicherheit', 'cyberyozh_official', 'Persy_PCP', 'teampcp', 'team_pcp', 'KaliCartel',
    'ZeroXusee1995', 'kited80293', 'Mtdmarolaz', 'DmitryRansom', 'Theanonpri1zrakcriminal',
    'Theanonpri1zrak', 'Darksec_007', 'lunarisS3C', 'lunarissecchat', 'Hackers_store0Cyberi1',
    'hackberegini', 'Dagger_of_Justice', 'XSSF.RU', 'Anonymous_Switzerland', 'XSSF', 'NoName057(16)',
    'noname05716_news', 'ddosia', 'nnm05716_it_vers', 'nnm05716english', 'MRHELL112scammer',
    'killnet_official', 'WeAreKillnet_Channel', 'killnet_team', 'ddosmap', 'OverTOR', 'DutyFreeForum',
    'DutyCrypto', 'xaknet_official', 'serverkillers', 'user_secc', 'hackers_void', 'cheats_cs_legacy',
    'WeAreKillnet_Official', 'usersec_collective', 'anonymoussudan', 'rootsec', 'darkstormteam',
    'Dark_StormTeam', 'imaxairu', 'noname05716_esp', 'DarkStormTeamOfficial', 'darkstormteamback',
    'CyberSorcerers', 'DrSinaway', 'GLITCHcracker', 'Dark_Storm_Team', 'SSSO_Official', 'peoplescyberarmy',
    'usersecc', 'WizardSec', 'CoupTeam', 'CoupTeamChat', 'AnonymousBotnet', 'WorldOfBotnet', 'ChatDDoS',
    'GlobalHackerGroup', 'BotnetKingdom', 'DataPremium_SSSO', 'firmware_fpv', 'KillNetSyndicate',
    'xaknet_team', 'TAndroidBeta', 'THEanonPR1ZRAKcriminal', 'CyberSerp_Official', 'KillMarket_Official',
    'lizard_squad', 'lizardsquad', 'cybercrewagain', 'Mhwear100', 'scatteredlapsus',
    'scattered_lapsus_hunters', 'slsh_ops', 'Inform_Zarya', 'anon_reborn', 'shinyhunters', 'blinglibra',
    'dragonforce_raas', 'TheCom', 'russ_user1', 'VoipSec', 'WeAreRootSec', 'Xerathvox', 'VDSyst3msX',
    'BlackWolves_Team', 'BEARITARMY', 'ITARMYOFRUSSIA', 'fadteam', 'blackbasta', 'LIZERDSQud',
    'geoint_lol', 'CIR48', 'CyberVolk', 'BMCorpo', 'Lizard_Squad_0', 'lizardsquad2', 'Lizard_Squad1',
    'lizardsquad01', 'omonmoscow', 'LeakAlarm', 'dataleak', 'NRTNewsEN', 'spide', 'haxor', 'databreaches',
    'alphv', 'sentence', 'hadow_Hunter', 'Spyd3rCrypt', 'pphm_chat', 'dstatcc', 'HackerToolsProx',
    'j76riat', 'dd0schat', 'opentunnel_id', 'eJPTv2_Exam', 'AKCHOPUK22', 'o1chatnow', 'MrzxRX', 'open_mtn',
    'MatrixORG', 'novvabridge', 'VeraXCheat', 'JokerDPR', 'ptescalator', 'kittysearchnews',
    'Z_Pentest_Alliance_ru', 'Cyber_01_HeLL_Gp', 'YourAnonRoot_', 'CyberVolk_V', 'Legionspacerf',
    'dstatru0', 'addlist', 'KILLNET', 'ServerKillers', 'D0rGe1st', 'PalachPro', 'Matryoshka_424',
    'OSINTHUNTERr', 'ShinyHuntCorp', 'Shinycorp', 'n2LP_wVf79c2YzM0', 'Destructionsquadj', 'V3lV3tTeam',
    'FinalSolutionsRe', 'FurryChatSad', '+lLW8UKom3tNhMDUy', 'legionspacerf', 'CyberVolk_V2',
    'theanonpr1zrak', 'nnm05716rusvers', '+E_aiQUTWsdZkOWU1', 'dewatablackhat', 'silenterrorsystem',
    'konco_e', 'nullsechackers', 'Hider_Nex', 'petrusinformation', 'WhiteRoseIntel',
    'worldofshellspayment', 'worldofshells', 'ord403', 'falcon_unit', 'SonsOfAnarchyGrouppp',
    '+PWXLfZ6E7mBiYWU1', 'BabayoErorSyteam', 'KeymousTG', '+S_ajHerTbKUwYTA0', 'BlackAxe', 'Black Axe',
    'TeamTNT', 'Shinyhunte.red',
    # --- añadidos de la lista actualizada (v1.22) ---
    'ONLYLEAKHOT', 'lulzsecback7', 'InformasiVyan', 'ENTHER_ERROR_SYSTEM', 'sanzzchpublic', 'gbpromosisanzz',
    'AreYouSecure', 'lolxdchat', 'Bugmohol_diary', 'DarkForums_HN', 'DarkForums_SU', 'DarkForums_io',
    'Qxcyber666', 'callmen3x', 'H3c4kedz_Hacker', 'GlobalDissident_comment', 'litecoinpricechat',
    'KGB_LEGACYDOX', 'devsbulletproof', 'LulzSecBlack', 'redXunits', 'redxchat0', 'hjhjjahajaj', 'netbotter',
    'AnonForJustice0', 'omnipus_tg', 'ETHSecurity', 'polemicize', '+iK7ypBGWTUJlOGI0', 'Arcanum_reserv',
    'Shady_93362', '+1EEFSS_3XG82Zjc6', 'arcanum-pentest.com', '+XHZdK3uFVARlYzZh', 'RVvoenkor',
    '+yM1NGYGCKQk3MGIx', 'nnm05716fra', '+qnvbmn_zhW1lZDQy', '+pCJr5PFN5Nc5NDNh', 'lineasrojas', 'guerrasygeo',
    'vamosarusia3264', 'atodapotencia', 'hackhaxx', '+5Q-AbruRPvs1ODg1', 'tass_es53577', 'QuietSecurity',
    'QuietSecRUS', 'qxcyberchat', 'xzarussec', 'tribute', 'unknown_cambodia', 'bnbshnick', 'K3YOFFF4CE',
    '+BOqzf8Luj_o3MTNl', 'harmonyxbt445', 'OfficialKantin', 'NorthTeamInvisible', 'h3llo_W0rld0', 'rusich_army',
    'wargonzo', 'tfhchatgc', 'blocusbcn', 'p4ndabuy', 'TemDarkbins', 'constanta_priority',
]

def tg_create_channels_file():
    """Crea tg_channels.txt con la lista incluida para que puedas editarla. NUNCA sobrescribe uno existente."""
    fp = TG_CHANNELS_PATH
    if os.path.exists(fp): return False
    with open(fp, "w", encoding="utf-8") as f:
        f.write("# tg_channels.txt — un canal por línea: usuario, @usuario, t.me/usuario o +invitación.\n"
                "# Las líneas que empiezan por # se ignoran. Lo que añadas aquí se suma a la lista incluida en el programa.\n")
        f.write("\n".join(TG_CHANNELS_BUILTIN) + "\n")
    try: _LIST_INFO["v"] = None
    except NameError: pass
    return True

def tg_load_channels(path=None, builtin=True, exact=False):
    """Lista de canales TAL CUAL: tg_channels.txt (si existe) + la lista incluida en el programa (tus nombres).
    Solo se quita t.me/ y las @. Mantiene +invitaciones, espacios, mayúsculas, acentos y nombres raros.
    (Los usuarios de Telegram no distinguen mayúsculas; las invitaciones + sí.)"""
    path = path or TG_CHANNELS_PATH
    out, seen = [], set()
    def add(s):
        s = re.sub(r"^(?:https?://)?(?:www\.)?(?:t|telegram)\.me/(?:s/)?", "", (s or "").strip(), flags=re.I).replace("@", "").strip()
        k = s if (s.startswith("+") or exact) else s.lower()
        if s and k not in seen:
            seen.add(k); out.append(s)
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"): add(line)
    if builtin and os.environ.get("OSINT_TG_NO_BUILTIN") != "1":
        for s in TG_CHANNELS_BUILTIN: add(s)
    return out

def cracker_dict_verbatim():
    """TODOS los nombres del diccionario tal cual (sin filtrar ni unir variantes). Solo se quitan duplicados exactos."""
    out, seen = [], set()
    for chunk in re.split(r"[\n,]+", _load_cracker_dict_raw()):
        s = chunk.strip().strip('"\'“”‘’')
        if s and s not in seen:
            seen.add(s); out.append(s)
    return out

def tg_username_variants(entry):
    """Variantes de usuario de un nombre que no es un usuario válido (BlackAxe / Black_Axe / NoName05716…)."""
    s = (entry or "").strip()
    if not s or s.startswith("+"): return []
    base = strip_accents(s)
    raw = re.sub(r"[^A-Za-z0-9]+", "", base)
    words = [w for w in re.split(r"[^A-Za-z0-9]+", base) if w]
    out = []
    for v in (raw, "_".join(words), raw.lower()):
        if v and _TG_USER_RX.match(v) and v != s and v not in out: out.append(v)
    return out

# ---------------------------------------------------------------- índice de grupos
_TG_COMMON = {"anonymous", "anon", "mirage", "legion", "warlock", "leviathan", "electrum", "quantum", "pandora",
              "genesis", "hunters", "embargo", "harmonic", "addlist", "knight", "enemy",
              "cyclops", "sarcoma", "interlock", "helldown", "beamed", "ragnarok", "snatch",
              "trojan", "krypton", "thallium", "plutonium", "iridium", "barium", "nickel",
              "zirconium", "potassium", "manganese", "reaper", "cicada", "agenda", "cheers"}
_TG_SHORT_OK = {"cl0p", "revil", "conti", "akira", "qilin", "zarya", "turla"}
_TG_GENERIC_PREFIX = {"anonymous", "anon", "cyber", "black", "blackhat", "hacker", "hackers",
                      "team", "ghost", "shadow", "dark", "storm", "kill", "world", "weare"}
_GI = {"ready": False, "map": {}, "display": {}, "members": {}}
_GI_LOCK = Lock()

def _gi_ok(sq):
    if not sq or sq.isdigit(): return False
    if sq in _TG_SHORT_OK or re.fullmatch(r"apt\d{1,2}", sq): return True
    return len(sq) >= 6 and sq not in _TG_COMMON

def _ensure_group_index():
    with _GI_LOCK:
        if _GI["ready"]: return
        _ensure_cracker_dict(); _ensure_kind_seeds()
        names = list(_CRACKER_NAMES)
        for kind in ("grupos", "ransomware", "ddos"):
            names.extend(_KIND_SEED_NAMES.get(kind, []))
        cand = {}
        for n in names:
            sq = norm_name(n).replace(" ", "")
            if _gi_ok(sq): cand.setdefault(sq, n)
        fam, roots = {}, []
        for sq in sorted(cand, key=lambda x: (len(x), x)):
            root = None
            for f in roots:
                if len(f) >= 6 and f not in _TG_GENERIC_PREFIX and sq.startswith(f):
                    root = f; break
            if root is None:
                roots.append(sq); root = sq
            fam[sq] = root
        display, mapping, members = {}, {}, {}
        for n in names:
            sq = norm_name(n).replace(" ", "")
            if sq in fam:
                if sq == fam[sq]: display[fam[sq]] = n          # el nombre más corto/limpio de la familia
                else: display.setdefault(fam[sq], n)
                members.setdefault(fam[sq], []).append(n)
                mapping.setdefault(sq, fam[sq])
                for v in _name_variants(n):
                    vs = norm_name(v).replace(" ", "")
                    if _gi_ok(vs): mapping.setdefault(vs, fam[sq])
        _GI["map"], _GI["display"], _GI["members"], _GI["ready"] = mapping, display, members, True

def tg_find_groups(text):
    """Grupos mencionados en un texto -> {group_key: n}. Usa n-gramas de 1-4 palabras."""
    _ensure_group_index()
    words = norm_name(text).split()
    M, found, n = _GI["map"], {}, len(words)
    for i in range(n):
        acc = ""
        for j in range(i, min(i + 4, n)):
            acc += words[j]
            fk = M.get(acc)
            if fk: found[fk] = found.get(fk, 0) + 1
    return found

def tg_guess_group(username):
    """Grupo al que pertenece un canal según su nombre (p.ej. killnet_reservs -> KillNet)."""
    _ensure_group_index()
    sq = norm_name(username).replace(" ", "")
    best = None
    for k, fk in _GI["map"].items():
        if len(k) >= 6 and k in sq and (best is None or len(k) > len(best[0])):
            best = (k, fk)
    if best: return best[1], _GI["display"].get(best[1], best[1])
    return None, None

def tg_resolve_group(name):
    """Texto del usuario -> (group_key, nombre_visible)."""
    _ensure_group_index()
    sq = norm_name(name).replace(" ", "")
    fk = _GI["map"].get(sq)
    if fk: return fk, _GI["display"].get(fk, name)
    for k, f in _GI["map"].items():
        if len(sq) >= 6 and (sq in k or k in sq) and len(k) >= 6:
            return f, _GI["display"].get(f, name)
    return sq, name

# ---------------------------------------------------------------- extracción de IOCs
_TG_FILE_TLD = {"txt", "exe", "zip", "rar", "png", "jpg", "jpeg", "gif", "pdf", "docx", "doc", "py",
                "js", "json", "html", "htm", "php", "dll", "apk", "mp4", "mp3", "sql", "csv", "7z",
                "xlsx", "log", "bat", "sh", "css", "xml", "md", "ini", "cfg", "bin", "iso", "tar", "gz"}
_TG_SKIP_DOMAINS = {"t.me", "telegram.org", "telegram.me", "telesco.pe", "youtube.com", "youtu.be",
                    "google.com", "github.com", "x.com", "twitter.com", "wikipedia.org", "facebook.com",
                    "instagram.com", "whatsapp.com", "tiktok.com", "reddit.com", "linkedin.com"}
_RX_IP4 = re.compile(r"(?<![\w.])((?:\d{1,3}\.){3}\d{1,3})(?!\w)(?!\.\d)")
_RX_DOMAIN = re.compile(r"(?<![\w@.-])((?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,24})(?![\w-])")
_RX_CVE = re.compile(r"\bCVE-\d{4}-\d{4,7}\b", re.I)
_RX_URL = re.compile(r"https?://[^\s<>\"'`)\]]+", re.I)
_RX_HASH = re.compile(r"(?<![0-9a-fA-F])(?:[0-9a-fA-F]{64}|[0-9a-fA-F]{40}|[0-9a-fA-F]{32})(?![0-9a-fA-F])")
_RX_EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
_RX_HASHTAG = re.compile(r"#(\w{3,40})")

def tg_extract(text):
    """Extrae IOCs de un mensaje. Acepta formas 'defanged' (hxxp, [.])."""
    out = {"ip": set(), "domain": set(), "cve": set(), "hashtag": set(), "country": set(),
           "url": set(), "md5": set(), "sha1": set(), "sha256": set(), "email": set()}
    if not text: return out
    t = text.replace("[.]", ".").replace("(.)", ".").replace("[dot]", ".").replace("hxxp", "http")
    for ip in _RX_IP4.findall(t):
        try:
            a = ipaddress.ip_address(ip)
            if a.is_global and not a.is_multicast: out["ip"].add(ip)
        except ValueError:
            pass
    low = t.lower()
    for d in _RX_DOMAIN.findall(low):
        tld = d.rsplit(".", 1)[-1]
        if tld in _TG_FILE_TLD or d in _TG_SKIP_DOMAINS or re.fullmatch(r"[\d.]+", d): continue
        if any(d.endswith("." + s) for s in _TG_SKIP_DOMAINS): continue
        out["domain"].add(d)
    for m in _RX_CVE.findall(t): out["cve"].add(m.upper())
    for h in _RX_HASHTAG.findall(text): out["hashtag"].add(h.lower())
    for h, rx, country in _COUNTRY_FAST:          # `h in low` es instantáneo; la regex solo corre si hay candidato
        if h in low and rx.search(low): out["country"].add(country)
    for u in _RX_URL.findall(t):
        u = u.rstrip(".,;:!?")
        host = (urllib.parse.urlparse(u).hostname or "").lower()
        if host and host not in _TG_SKIP_DOMAINS and not any(host.endswith("." + s) for s in _TG_SKIP_DOMAINS):
            out["url"].add(u[:300])
    for hx in _RX_HASH.findall(t):
        h = hx.lower()
        out[{32: "md5", 40: "sha1", 64: "sha256"}[len(h)]].add(h)
    for em in _RX_EMAIL.findall(t): out["email"].add(em.lower())
    return out

def defang(v):
    """Para mostrar IPs/dominios sin que sean enlaces activos."""
    return (v or "").replace(".", "[.]")

# ---------------------------------------------------------------- parseo de t.me/s/<canal>
def _tg_num(s):
    s = (s or "").strip().replace(",", "").replace(" ", "")
    try:
        if s[-1:].upper() == "K": return int(float(s[:-1]) * 1000)
        if s[-1:].upper() == "M": return int(float(s[:-1]) * 1000000)
        return int(float(s))
    except Exception:
        return None

def tg_parse(page, canal):
    """Devuelve {'meta': {...}, 'messages': [...], 'has_info': bool} desde el HTML público."""
    meta = {}
    m = re.search(r'tgme_channel_info_header_title"[^>]*>(.*?)</div>', page, re.S)
    if m: meta["title"] = clean_html(m.group(1))[:200]
    m = re.search(r'tgme_channel_info_description"[^>]*>(.*?)</div>', page, re.S)
    if m: meta["description"] = clean_html(re.sub(r"<br\s*/?>", "\n", m.group(1)))[:600]
    for val, typ in re.findall(r'counter_value">([^<]+)</span>\s*<span class="counter_type">([^<]+)</span>', page):
        if typ.lower().startswith(("subscriber", "member")): meta["subscribers"] = val.strip()
    has_info = "tgme_channel_info" in page
    meta.update(_tg_meta_extra(page))
    msgs = []
    for blk in page.split('<div class="tgme_widget_message_wrap')[1:]:
        dp = re.search(r'data-post="([^"]+)"', blk)
        if not dp: continue
        post = dp.group(1)
        try: mid = int(post.rsplit("/", 1)[-1])
        except ValueError: continue
        tm = re.search(r'tgme_widget_message_text[^"]*"[^>]*>(.*?)</div>', blk, re.S)
        raw = tm.group(1) if tm else ""
        links = [h for h in re.findall(r'href="([^"]+)"', raw) if safe_url(h) and "t.me/" not in h]
        text = clean_html(re.sub(r"<br\s*/?>", "\n", raw))
        if links: text = (text + "\n" + " ".join(html.unescape(l) for l in links)).strip()
        dt = re.search(r'<time[^>]*datetime="([^"]+)"', blk)
        views = re.search(r'tgme_widget_message_views">([^<]+)<', blk)
        fw = re.search(r'tgme_widget_message_forwarded_from_name"[^>]*>(.*?)</', blk, re.S)
        msgs.append({"id": mid, "date": dt.group(1) if dt else None, "text": text[:4000],
                     "views": _tg_num(views.group(1)) if views else None,
                     "fwd": clean_html(fw.group(1))[:120] if fw else None,
                     "url": f"https://t.me/{canal}/{mid}"})
    return {"meta": meta, "messages": msgs, "has_info": has_info}

# ---------------------------------------------------------------- scraping: lógica de Andrómeda (JSON → directo → RSS)
_TG_UAS = ['Mozilla/5.0 (X11; Linux x86_64; rv:124.0) Gecko/20100101 Firefox/124.0', 'Mozilla/5.0 (X11; Linux x86_64; rv:125.0) Gecko/20100101 Firefox/125.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 Edg/124.0.2478.51', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36 Edg/125.0.2535.67', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 Edg/124.0.2478.51', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 OPR/110.0.0.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36 OPR/111.0.0.0', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 OPR/110.0.0.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Brave/124.0.6367.118 Chrome/124.0.6367.118 Safari/537.36', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Brave/125.0.6422.76 Chrome/125.0.6422.76 Safari/537.36', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Brave/124.0.6367.118 Chrome/124.0.6367.118 Safari/537.36', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 Vivaldi/6.8.3351.71', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36 Vivaldi/6.9.3447.48', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 Vivaldi/6.8.3351.71', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Safari/605.1.15', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Safari/605.1.15', 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1', 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1', 'Mozilla/5.0 (iPad; CPU OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1', 'Mozilla/5.0 (iPad; CPU OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1', 'Mozilla/5.0 (Linux; Android 15; SM-S938B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.6422.165 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 15; Pixel 9 Pro) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.6422.165 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 14; SM-S921B) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/25.0 Chrome/124.0.6367.180 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 14; SM-S928U) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.6367.179 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 13; SM-A536U) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.6312.118 Mobile Safari/537.36', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:120.0) Gecko/20100101 Firefox/120.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:122.0) Gecko/20100101 Firefox/122.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:123.0) Gecko/20100101 Firefox/123.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:124.0) Gecko/20100101 Firefox/124.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:125.0) Gecko/20100101 Firefox/125.0', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7; rv:120.0) Gecko/20100101 Firefox/120.0', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7; rv:121.0) Gecko/20100101 Firefox/121.0', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7; rv:122.0) Gecko/20100101 Firefox/122.0', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7; rv:123.0) Gecko/20100101 Firefox/123.0', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7; rv:124.0) Gecko/20100101 Firefox/124.0', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7; rv:125.0) Gecko/20100101 Firefox/125.0', 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36', 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36', 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36', 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36', 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36', 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36', 'Mozilla/5.0 (X11; Linux x86_64; rv:120.0) Gecko/20100101 Firefox/120.0', 'Mozilla/5.0 (X11; Linux x86_64; rv:121.0) Gecko/20100101 Firefox/121.0', 'Mozilla/5.0 (X11; Linux x86_64; rv:122.0) Gecko/20100101 Firefox/122.0', 'Mozilla/5.0 (X11; Linux x86_64; rv:123.0) Gecko/20100101 Firefox/123.0', 'Mozilla/5.0 (X11; Linux x86_64; rv:124.0) Gecko/20100101 Firefox/124.0', 'Mozilla/5.0 (X11; Linux x86_64; rv:125.0) Gecko/20100101 Firefox/125.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36 Edg/121.0.0.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36 Edg/122.0.0.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36 Edg/123.0.0.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 Edg/124.0.0.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36 Edg/125.0.0.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 OPR/106.0.0.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36 OPR/107.0.0.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36 OPR/108.0.0.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36 OPR/109.0.0.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 OPR/110.0.0.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36 OPR/111.0.0.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Brave/1.50.114 Chrome/120.0.0.0 Safari/537.36', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Brave/1.51.118 Chrome/121.0.0.0 Safari/537.36', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Brave/1.52.122 Chrome/122.0.0.0 Safari/537.36', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Brave/1.53.126 Chrome/123.0.0.0 Safari/537.36', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Brave/1.54.130 Chrome/124.0.0.0 Safari/537.36', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Brave/1.55.134 Chrome/125.0.0.0 Safari/537.36', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Brave/1.50.114 Chrome/120.0.0.0 Safari/537.36', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Brave/1.51.118 Chrome/121.0.0.0 Safari/537.36', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Brave/1.52.122 Chrome/122.0.0.0 Safari/537.36', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Brave/1.53.126 Chrome/123.0.0.0 Safari/537.36', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Brave/1.54.130 Chrome/124.0.0.0 Safari/537.36', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Brave/1.55.134 Chrome/125.0.0.0 Safari/537.36', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Vivaldi/6.5.3206.63', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36 Vivaldi/6.6.3271.61', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36 Vivaldi/6.7.3329.29', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36 Vivaldi/6.8.3351.71', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 Vivaldi/6.9.3447.48', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Vivaldi/6.5.3206.63', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36 Vivaldi/6.6.3271.61', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36 Vivaldi/6.7.3329.29', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36 Vivaldi/6.8.3351.71', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 Vivaldi/6.9.3447.48', 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1', 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Mobile/15E148 Safari/604.1', 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Mobile/15E148 Safari/604.1', 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.3 Mobile/15E148 Safari/604.1', 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Mobile/15E148 Safari/604.1', 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1', 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1', 'Mozilla/5.0 (iPad; CPU OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1', 'Mozilla/5.0 (iPad; CPU OS 17_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Mobile/15E148 Safari/604.1', 'Mozilla/5.0 (iPad; CPU OS 17_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Mobile/15E148 Safari/604.1', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 Chromium/124.0.6367.118', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36 Chromium/125.0.6422.76', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 Chromium/124.0.6367.118', 'Mozilla/5.0 (PlayStation 4; 9.00) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0 Safari/605.1.15', 'Mozilla/5.0 (PlayStation 5; 5.00) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Safari/605.1.15', 'Mozilla/5.0 (Xbox One; WebKit/537.36) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 Edge/124.0.0.0', 'Mozilla/5.0 (Xbox Series X; WebKit/537.36) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36 Edge/125.0.0.0', 'Mozilla/5.0 (Nintendo Switch; WebKit/537.36) AppleWebKit/537.36 (KHTML, like Gecko) NF/5.0.0', 'Mozilla/5.0 (SMART-TV; Linux; Tizen 7.0) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/24.0 Chrome/124.0.6367.180 Safari/537.36', 'Mozilla/5.0 (SMART-TV; Linux; Tizen 8.0) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/25.0 Chrome/125.0.6422.165 Safari/537.36', 'Mozilla/5.0 (Linux; Android 14; SM-S911B) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/24.0 Chrome/124.0.6367.180 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 13; SM-A536B) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/23.0 Chrome/123.0.6312.118 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 12; SM-M536B) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/22.0 Chrome/122.0.6261.119 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 11; Redmi Note 10 Pro) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.6367.179 Mobile Safari/537.36', 'Mozilla/5.0 (Android 14; Mobile; rv:124.0) Gecko/124.0 Firefox/124.0', 'Mozilla/5.0 (Android 13; Mobile; rv:125.0) Gecko/125.0 Firefox/125.0', 'Mozilla/5.0 (Android 12; Tablet; rv:124.0) Gecko/124.0 Firefox/124.0', 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) FxiOS/124.0 Mobile/15E148 Safari/605.1.15', 'Mozilla/5.0 (Linux; Android 14; SM-S928B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.6367.179 Mobile Safari/537.36 EdgA/124.0.2478.80', 'Mozilla/5.0 (Linux; Android 13; SM-A536B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.6312.118 Mobile Safari/537.36 EdgA/123.0.2420.65', 'Mozilla/5.0 (Linux; Android 14; SM-S911B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.6367.179 Mobile Safari/537.36 OPR/74.0.0.0', 'Mozilla/5.0 (Linux; Android 13; SM-A536B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.6312.118 Mobile Safari/537.36 OPR/73.0.0.0', 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) OPiOS/74.0.0.0 Mobile/15E148 Safari/605.1.15', 'Mozilla/5.0 (Linux; Android 14; SM-S911B) AppleWebKit/537.36 (KHTML, like Gecko) Brave/124.0.6367.179 Chrome/124.0.6367.179 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 13; SM-A536B) AppleWebKit/537.36 (KHTML, like Gecko) Brave/123.0.6312.118 Chrome/123.0.6312.118 Mobile Safari/537.36', 'Mozilla/5.0 (iPad; CPU OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1', 'Mozilla/5.0 (iPad; CPU OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36 Edg/125.0.2535.67', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:125.0) Gecko/20100101 Firefox/125.0', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15', 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15 Epiphany/44.0', 'Mozilla/5.0 (X11; Linux x86_64; rv:124.0) Gecko/20100101 Firefox/124.0 GNOME/44', 'Mozilla/5.0 (Windows NT 6.3; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36', 'Mozilla/5.0 (Windows NT 6.1; Win64; x64; rv:124.0) Gecko/20100101 Firefox/124.0', 'Mozilla/5.0 (Windows NT 6.3; Win64; x64; rv:124.0) Gecko/20100101 Firefox/124.0', 'Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.6422.165 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 14; OnePlus 12) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.6367.179 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 13; Xiaomi 13 Pro) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.6312.118 Mobile Safari/537.36', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36 OPR/111.0.0.0', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 OPR/110.0.0.0', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36 OPR/111.0.0.0']
_TG_LIBS = {}
_TG_CFG = {"pausa": 0.0}
_TG_THROTTLE = {"until": 0.0, "level": 0, "note": ""}
_TG_THROTTLE_LOCK = Lock()

def _tg_lib(name):
    """Importa requests / bs4 / feedparser si existen (Andrómeda los usa). Sin ellos, usa solo la librería estándar."""
    if name not in _TG_LIBS:
        try: _TG_LIBS[name] = __import__(name)
        except Exception: _TG_LIBS[name] = None
    return _TG_LIBS[name]

_TG_LANGS = ["es-ES,es;q=0.9,en;q=0.8", "en-US,en;q=0.9", "en-GB,en;q=0.9,es;q=0.6", "ru-RU,ru;q=0.9,en;q=0.8",
             "fr-FR,fr;q=0.9,en;q=0.8", "de-DE,de;q=0.9,en;q=0.8", "pt-BR,pt;q=0.9,en;q=0.8", "it-IT,it;q=0.9,en;q=0.8"]
_TG_REFS = [None, None, "https://t.me/", "https://www.google.com/", "https://duckduckgo.com/", "https://www.bing.com/"]
_TG_STATS = {"rot": 0, "n429": 0}
_TG_LOCAL = local()
_TG_PROXIES = {"v": None}

def _tg_max_wait():
    try: return max(1.0, float(os.environ.get("OSINT_TG_MAX_WAIT", "15")))
    except ValueError: return 15.0

def _tg_proxies():
    """Proxies opcionales (como PROXY_LIST de Andrómeda): OSINT_PROXIES o proxies.txt (uno por línea)."""
    if _TG_PROXIES["v"] is None:
        lst = [p.strip() for p in os.environ.get("OSINT_PROXIES", "").split(",") if p.strip()]
        pf = os.environ.get("OSINT_PROXY_FILE", "proxies.txt")
        if os.path.isfile(pf):
            try:
                with open(pf, "r", encoding="utf-8", errors="replace") as f:
                    lst += [x.strip() for x in f if x.strip() and not x.startswith("#")]
            except Exception:
                pass
        _TG_PROXIES["v"] = lst
    return _TG_PROXIES["v"]

def _tg_new_identity():
    """Un 'usuario' nuevo: User-Agent, idioma, referer, sesión (cookies/conexión) y, si hay, proxy distintos."""
    ident = {"ua": random.choice(_TG_UAS), "lang": random.choice(_TG_LANGS), "ref": random.choice(_TG_REFS),
             "dnt": random.random() < 0.3, "n": 0, "limit": random.randint(25, 60), "session": None, "proxy": None}
    px = _tg_proxies()
    if px: ident["proxy"] = random.choice(px)
    rq = _tg_lib("requests")
    if rq is not None:
        try: ident["session"] = rq.Session()
        except Exception: pass
    return ident

def _tg_identity(rotate=False):
    """Identidad del hilo actual; se renueva si se pide (tras un 429) o cada 25-60 peticiones."""
    ident = getattr(_TG_LOCAL, "ident", None)
    if ident is None or rotate or ident["n"] >= ident["limit"]:
        if ident is not None:
            _TG_STATS["rot"] += 1
            try:
                if ident.get("session") is not None: ident["session"].close()
            except Exception:
                pass
        ident = _tg_new_identity(); _TG_LOCAL.ident = ident
    ident["n"] += 1
    return ident

def tg_browser_headers(ident=None):
    """Headers de navegador de la identidad (mismos campos que get_browser_headers() de Andrómeda, sin 'br')."""
    ident = ident or _tg_identity()
    h = {"User-Agent": ident["ua"],
         "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
         "Accept-Language": ident["lang"], "Accept-Encoding": "gzip, deflate", "Connection": "keep-alive",
         "Upgrade-Insecure-Requests": "1", "Cache-Control": "max-age=0"}
    if ident.get("ref"): h["Referer"] = ident["ref"]
    if ident.get("dnt"): h["DNT"] = "1"
    return h

def _tg_throttle_wait():
    while not _TG_STOP.is_set():
        d = _TG_THROTTLE["until"] - time.time()
        if d <= 0: return
        time.sleep(min(d, 1.0))

def _tg_throttle_hit(wait):
    """Pausa común MUY corta (<= 3 s) para que no se lancen todos los hilos a la vez tras un 429. Nunca horas."""
    with _TG_THROTTLE_LOCK:
        _TG_THROTTLE["until"] = max(_TG_THROTTLE["until"], time.time() + min(float(wait) * 0.5, 3.0))
        _TG_THROTTLE["note"] = ("Telegram limitó las peticiones: se cambia de identidad (User-Agent y sesión) y se reintenta en "
                                + str(int(wait)) + " s; no se espera lo que pide Telegram")

def _tg_throttle_ok():
    if _TG_THROTTLE["note"] and time.time() > _TG_THROTTLE["until"] + 30:
        _TG_THROTTLE["note"] = ""

_TG_HARD = float(os.environ.get("OSINT_TG_HARD_TIMEOUT", "30") or 30)        # tope TOTAL por petición (el timeout de requests solo vigila el silencio)
_TG_STALL_SECS = float(os.environ.get("OSINT_TG_STALL_SECS", "120") or 120)

class _TGGate:
    """Controla cuántas peticiones HTTP van a la vez y con qué retraso aleatorio. Empieza prudente (12 a la vez, sin retraso),
    sube despacio mientras Telegram responde bien y, ante un 429/timeout, baja a la mitad y añade un retraso que se relaja solo.
    Así el escaneo busca el ritmo que Telegram tolera en vez de chocar contra el límite."""
    def __init__(self, limit=64, maxl=64):
        self.cv = Condition(); self.inflight = 0; self.limit = limit; self.max = maxl; self.ok = 0; self.delay = 0.0
        self.holders = {}; self.seq = 0
    def configure(self, limit, maxl):
        with self.cv:
            self.max = max(1, int(maxl)); self.limit = max(1, min(int(limit), self.max)); self.ok = 0; self.delay = 0.0
            self.inflight = 0; self.holders.clear()                       # un sondeo nuevo empieza limpio (permisos de antes ya no cuentan)
            self.cv.notify_all()
    def reset(self):
        """Desatasco: libera todos los permisos y vuelve al ritmo prudente inicial (lo que antes hacía parar y reiniciar)."""
        with self.cv:
            self.inflight = 0; self.holders.clear(); self.limit = max(1, min(12, self.max)); self.ok = 0; self.delay = 0.0
            self.cv.notify_all()
    def _reclaim(self):
        now = time.time()
        for t in [t for t, t0 in self.holders.items() if now - t0 > _TG_HARD + 15]:      # petición colgada: su permiso se recupera
            del self.holders[t]; self.inflight = max(0, self.inflight - 1)
    def acquire(self):
        with self.cv:
            while self.inflight >= self.limit and not _TG_STOP.is_set():
                self.cv.wait(2.0)
                self._reclaim()
            self.seq += 1; tok = self.seq; self.holders[tok] = time.time(); self.inflight += 1
            return tok
    def release(self, good, tok=None):
        with self.cv:
            if tok is not None and tok not in self.holders:               # ya se había recuperado (estaba colgada): no se descuenta dos veces
                self.cv.notify(); return
            if tok is not None: del self.holders[tok]
            self.inflight = max(0, self.inflight - 1)
            if good:
                self.ok += 1
                self.delay = self.delay * 0.97 if self.delay > 0.02 else 0.0
                if self.ok >= max(8, self.limit) and self.limit < self.max:
                    old = self.limit
                    self.limit = min(self.max, self.limit + max(1, self.limit // 8)); self.ok = 0
                    self.cv.notify(self.limit - old + 1)
            else:
                self.limit = max(min(2, self.max), self.limit // 2); self.ok = 0
                self.delay = min(2.0, max(0.2, self.delay * 2))
            self.cv.notify()
    def wake(self):
        with self.cv: self.cv.notify_all()

_TG_GATE = _TGGate()

def _quiet_close(resp):
    """Cierra a la fuerza una respuesta colgada (shutdown del socket: despierta al hilo que está bloqueado leyendo)."""
    import socket as _sk
    try:
        raw = getattr(resp, "raw", resp)
        sock = getattr(getattr(getattr(getattr(raw, "_fp", None), "fp", None), "raw", None), "_sock", None)
        if sock is not None: sock.shutdown(_sk.SHUT_RDWR)
    except Exception:
        pass
    try: resp.close()
    except Exception: pass

def _tg_bounded(fn, limit):
    """Ejecuta fn(box) en un hilo y espera como mucho `limit` s: una petición colgada (servidor que gotea datos, DNS…) ya no
    bloquea a quien la espera ni retiene su permiso."""
    box = {}
    def run():
        try: box["r"] = fn(box)
        except BaseException as e: box["e"] = e
    th = Thread(target=run, daemon=True); th.start(); th.join(limit)
    if th.is_alive():
        if box.get("resp") is not None: Thread(target=_quiet_close, args=(box["resp"],), daemon=True).start()
        raise TimeoutError("la petición tardó más de %d s (se abandona y se sigue)" % limit)
    if "e" in box: raise box["e"]
    return box["r"]

def _tg_read(r, t0, cap=4000000):
    """Cuerpo de una respuesta urllib con tope TOTAL de tiempo y tamaño."""
    buf, n = [], 0
    while True:
        ch = r.read(65536)
        if not ch: break
        buf.append(ch); n += len(ch)
        if time.time() - t0 > _TG_HARD: raise TimeoutError("lectura demasiado lenta (más de %d s)" % _TG_HARD)
        if n > cap: break
    return b"".join(buf)

def _tg_get(url, timeout=10):
    """(status, texto). Como Andrómeda: ante un 429 NO se espera lo que pide Telegram (pueden ser horas): el hilo cambia de
    identidad (otro User-Agent, otra sesión y, si hay, otro proxy) y reintenta tras 2, 4, 8 s (+azar, máx. OSINT_TG_MAX_WAIT)."""
    cap = _tg_max_wait()
    for intento in range(4):
        _tg_throttle_wait()
        if _TG_STOP.is_set(): return 0, ""
        ident = _tg_identity(rotate=(intento > 0))
        h = tg_browser_headers(ident); good = False; st, text = 0, ""
        d = _TG_GATE.delay + (0.05 if _TG_GATE.limit > 16 else 0.0)            # retraso aleatorio adaptativo (menos robótico)
        if d: time.sleep(random.uniform(0, d))
        tok = _TG_GATE.acquire(); t0 = time.time()
        try:
            px = {"http": ident["proxy"], "https": ident["proxy"]} if ident.get("proxy") else None
            def _one(box, url=url, h=h, px=px, ident=ident, timeout=timeout):
                rq = _tg_lib("requests")
                if rq is not None:
                    getter = ident["session"].get if ident.get("session") is not None else rq.get
                    r = getter(url, timeout=(min(timeout, 8), timeout), headers=h, proxies=px, stream=True)
                    box["resp"] = r
                    try:
                        buf, n = [], 0
                        for ch in r.iter_content(65536):
                            buf.append(ch); n += len(ch)
                            if n > 4000000: break
                        ct = (r.headers.get("Content-Type") or "").lower()
                        return r.status_code, b"".join(buf).decode(r.encoding if (r.encoding and "charset" in ct) else "utf-8", "replace")
                    finally:
                        r.close()
                opener = urllib.request.build_opener(*([urllib.request.ProxyHandler(px)] if px else []))
                req = urllib.request.Request(url, headers=h)
                try:
                    with opener.open(req, timeout=timeout) as r:
                        box["resp"] = r
                        data, enc, st_ = r.read(4000000), (r.headers.get("Content-Encoding") or "").lower(), r.status
                except urllib.error.HTTPError as e:
                    st_, data, enc = e.code, b"", ""
                if data and "gzip" in enc: data = gzip.decompress(data)
                elif data and "deflate" in enc:
                    try: data = zlib.decompress(data)
                    except zlib.error: data = zlib.decompress(data, -zlib.MAX_WBITS)
                return st_, data.decode("utf-8", "replace")
            st, text = _tg_bounded(_one, _TG_HARD)
            good = (st not in (403, 429) and st < 500)
        finally:
            _TG_GATE.release(good, tok)
        if st == 429 or (st == 403 and intento == 0):
            _TG_STATS["n429"] += 1
            wait = min(2 * (2 ** intento) + random.uniform(0, 1), cap)
            _tg_throttle_hit(wait)
            time.sleep(wait)                      # solo espera este hilo, y poco
            continue
        _tg_throttle_ok()
        return st, text
    return 429, ""

def _tg_q(canal):
    """El nombre del canal tal cual, solo codificado para la URL (espacios, acentos…)."""
    return urllib.parse.quote(canal, safe="+_-.()!~*'")

def _tg_meta_extra(page):
    """Metadatos extra de la cabecera del canal: @handle, contadores, verificado, foto, ID del canal."""
    ex = {}
    m = re.search(r'tgme_channel_info_header_username"[^>]*>\s*<a[^>]*>@?([^<]+)</a>', page)
    if m: ex["handle"] = m.group(1).strip()
    counters = {}
    for val, typ in re.findall(r'counter_value">([^<]+)</span>\s*<span class="counter_type">([^<]+)</span>', page):
        counters[typ.strip().lower()] = val.strip()
    if counters: ex["counters"] = counters
    if re.search(r'class="[^"]*verified-icon', page): ex["verified"] = 1
    m = re.search(r'tgme_page_photo_image[^>]*>\s*<img[^>]+src="([^"]+)"', page)
    if m: ex["photo_url"] = html.unescape(m.group(1))
    m = re.search(r'data-view="([^"]+)"', page)
    if m:                      # data-view es base64 de un JSON con el ID interno del canal ("c")
        try:
            v = m.group(1)
            txt = base64.urlsafe_b64decode(v + "=" * (-len(v) % 4)).decode("utf-8", "ignore")
            mc = re.search(r'"c"\s*:\s*(-?\d+)', txt)
            if mc: ex["channel_id"] = mc.group(1)
        except Exception:
            pass
    return ex

def _tg_parse_bs4(page, canal):
    """Parser de Andrómeda (BeautifulSoup) con sus mismos selectores; se usa si el parser rápido no ve mensajes."""
    BS = getattr(_tg_lib("bs4"), "BeautifulSoup", None)
    if BS is None: return []
    soup = BS(page, "html.parser")
    nodes = (soup.find_all("div", class_="tgme_widget_message") or soup.find_all("div", class_="tgme_widget_message_wrap")
             or soup.find_all("div", attrs={"data-post": True}))
    out = []
    for msg in nodes:
        a = msg.find("a", class_="tgme_widget_message_date") or msg.find("a", href=True)
        if not a: continue
        link = a["href"]
        if not link.startswith("http"): link = "https://t.me" + link
        mm = re.search(r"/(\d+)(?:\?.*)?$", link)
        if not mm: continue
        tt = msg.find("time")
        text_div = msg.find("div", class_="tgme_widget_message_text") or msg.find("div", class_="message_text")
        text = text_div.get_text(separator=" ", strip=True) if text_div else ""
        if text_div:
            ext = [x["href"] for x in text_div.find_all("a", href=True) if safe_url(x["href"]) and "t.me/" not in x["href"]]
            if ext: text = (text + "\n" + " ".join(ext)).strip()
        vs = msg.find("span", class_="tgme_widget_message_views")
        fw = msg.find(class_="tgme_widget_message_forwarded_from_name")
        out.append({"id": int(mm.group(1)), "date": tt.get("datetime") if tt and tt.get("datetime") else None,
                    "text": text[:4000], "views": _tg_num(vs.get_text(strip=True)) if vs else None,
                    "fwd": fw.get_text(strip=True)[:120] if fw else None, "url": link})
    return out

def _tg_stage_json(canal):
    """Paso 1 de Andrómeda: t.me/s/<canal>?embed=1&mode=tme y su JSON embebido (si existe)."""
    url = f"https://t.me/s/{_tg_q(canal)}?embed=1&mode=tme"
    text = None
    for attempt in range(3):
        try: st, body = _tg_get(url)
        except Exception:
            if attempt == 2: return []
            time.sleep(2); continue
        if st == 200: text = body; break
        if st in (403, 404): return []
        if attempt < 2: time.sleep(2)
    if text is None: return []
    out = []
    for body in re.findall(r'<script[^>]*type=["\']application/json["\'][^>]*>(.*?)</script>', text, re.S | re.I):
        if "window.TelegramChannel" in body or "messages" in body:
            try: data = json.loads(body)
            except Exception: continue
            for m in (data.get("messages") or []) if isinstance(data, dict) else []:
                if m.get("message") and m.get("id"):
                    out.append({"id": int(m["id"]), "text": str(m["message"])[:4000], "views": m.get("views"), "fwd": None,
                                "date": datetime.fromtimestamp(m["date"], timezone.utc).isoformat() if m.get("date") else None,
                                "url": f"https://t.me/{canal}/{m['id']}"})
            if out: return out
    return []

def _tg_stage_direct(canal, before=None):
    """Paso 2 de Andrómeda: t.me/s/<canal>. Devuelve (estado, resultado, error); estado: ok | inactivo | error."""
    empty = {"meta": {}, "messages": [], "has_info": False}
    url = f"https://t.me/s/{_tg_q(canal)}" + (f"?before={before}" if before else "")
    text, last = None, None
    for attempt in range(3):
        try: st, body = _tg_get(url)
        except Exception as e:
            last = str(e)[:150]
            if attempt == 2: return "error", empty, last
            time.sleep(2); continue
        if st == 404: return "inactivo", empty, "404"
        if st == 200: text = body; break
        last = f"HTTP {st}"
        if attempt < 2: time.sleep(2)
    if text is None: return "error", empty, last
    if "Channel not found" in text or "If you have Telegram" in text: return "inactivo", empty, "no existe / restringido"
    res = tg_parse(text, canal)                         # parser rápido (poca CPU)
    if not res["messages"]: res["messages"] = _tg_parse_bs4(text, canal)   # parser de Andrómeda
    return "ok", res, None

def _tg_rss_items(text):
    fp = _tg_lib("feedparser")
    out = []
    if fp is not None:
        for e in fp.parse(text).entries:
            out.append((e.get("link", ""), e.get("title", ""), e.get("summary", "") or e.get("description", ""),
                        e.get("published", "")))
        return out
    root = ET.fromstring(text)
    for node in root.iter():
        if _local(node.tag) not in ("item", "entry"): continue
        d = {}
        for ch in node:
            n = _local(ch.tag)
            if n == "link": d["link"] = ch.get("href") or (ch.text or "").strip()
            elif n in ("title", "description", "summary", "content", "pubDate", "published", "updated") and n not in d:
                d[n] = ch.text or ""
        out.append((d.get("link", ""), clean_html(d.get("title", "")),
                    clean_html(d.get("description") or d.get("summary") or d.get("content") or ""),
                    d.get("pubDate") or d.get("published") or d.get("updated") or ""))
    return out

def _tg_stage_rss(canal):
    """Paso 3 de Andrómeda: RSS (tg.i-c-a.su, y también rsshub / rss-bridge de su lista de servicios)."""
    for tpl in ("https://tg.i-c-a.su/rss/{}?limit=100", "https://rsshub.app/telegram/channel/{}",
                "https://rss-bridge.su/telegram/channel/{}"):
        try: st, text = _tg_get(tpl.format(_tg_q(canal)), timeout=12)
        except Exception: continue
        if st != 200 or not (text or "").strip(): continue
        try: items = _tg_rss_items(text)
        except Exception: continue
        out = []
        for link, title, desc, pub in items:
            mm = re.search(r"/(\d+)/?(?:\?.*)?$", link or "")
            mid = int(mm.group(1)) if mm else 2000000000 + (zlib.crc32((link or title).encode("utf-8", "ignore")) & 0x7fffffff)
            date = None
            for fn in (lambda s: parsedate_to_datetime(s).astimezone(timezone.utc).isoformat(),
                       lambda s: datetime.fromisoformat(s.replace("Z", "+00:00")).isoformat()):
                try: date = fn(pub); break
                except Exception: pass
            text_ = clean_html(desc) or title
            if text_: out.append({"id": mid, "date": date, "text": text_[:4000], "views": None, "fwd": None,
                                  "url": link or f"https://t.me/{canal}/{mid}"})
        if out: return out
    return []

def _tg_stage_invite(canal):
    """Enlace de invitación t.me/+HASH: lee lo público de la página de unión (título, descripción, miembros, foto) y, si la
    página enlaza a una vista previa pública (t.me/s/usuario), devuelve ese usuario. Pasivo: no se une a nada."""
    h = canal if canal.startswith("+") else "+" + canal
    try: st, text = _tg_get("https://t.me/" + urllib.parse.quote(h, safe="+_-"))
    except Exception as e: return "error", {}, None, str(e)[:150]
    if st == 404: return "inactivo", {}, None, "404"
    if st != 200: return "error", {}, None, "HTTP " + str(st)
    meta = {}
    m = re.search(r'tgme_page_title[^>]*>\s*(?:<span[^>]*>)?(.*?)(?:</span>)?\s*</div>', text, re.S)
    if m: meta["title"] = clean_html(m.group(1))[:200]
    m = re.search(r'tgme_page_description[^>]*>(.*?)</div>', text, re.S)
    if m: meta["description"] = clean_html(re.sub(r"<br\s*/?>", "\n", m.group(1)))[:600]
    m = re.search(r'tgme_page_extra[^>]*>(.*?)</div>', text, re.S)
    if m:
        extra = clean_html(m.group(1))
        mm = re.search(r"([\d\s.,]+[KkMm]?)\s*(?:subscribers|members|suscriptores|miembros)", extra, re.I)
        if mm: meta["subscribers"] = mm.group(1).strip()
    m = re.search(r'tgme_page_photo_image[^>]*>\s*<img[^>]+src="([^"]+)"', text)
    if m: meta["photo_url"] = html.unescape(m.group(1))
    user = None
    for rx in (r'href="https?://t\.me/s/([A-Za-z][A-Za-z0-9_]{3,31})', r'tg://resolve\?domain=([A-Za-z][A-Za-z0-9_]{3,31})',
               r'property="og:url"\s+content="https?://t\.me/([A-Za-z][A-Za-z0-9_]{3,31})"'):
        mm = re.search(rx, text)
        if mm: user = mm.group(1); break
    if not meta.get("title") and not user: return "inactivo", {}, None, "enlace no válido o caducado"
    return "ok", meta, user, None

def _tg_looks_invite(canal):
    return canal.startswith("+") or (bool(re.match(r"^[A-Za-z0-9_-]{16}$", canal)) and bool(re.search(r"\d", canal))
                                     and bool(re.search(r"[A-Z]", canal)) and bool(re.search(r"[a-z]", canal)))

def _tg_scrape_invite(canal, last_id, pages, backfill):
    est, imeta, user, ierr = _tg_stage_invite(canal)
    if est == "error": return canal, "error", {}, [], ierr
    if est == "inactivo": return canal, "inactivo", {}, [], None
    if user:
        r = tg_scrape_channel(user, last_id, pages, backfill)     # misma lógica sobre el usuario público hallado
        if r[3]:
            meta = dict(r[2])
            for k, v in imeta.items(): meta.setdefault(k, v)
            meta["handle"] = user; meta["via"] = "invitación → " + str(meta.get("via") or "?")
            return canal, "ok", meta, r[3], None
        imeta["handle"] = user
    imeta["via"] = "invitación"
    return canal, "invitacion", imeta, [], None

def tg_scrape_channel(canal, last_id=0, pages=2, backfill=False):
    """Escanea un canal con la lógica de Andrómeda: JSON → directo → RSS (y la página pública de las invitaciones +).
    pages<=0 = todas las páginas. Devuelve (canal, status, meta, msgs, error).
    status: ok | invitacion | inactivo | vacio | sin_preview | error | cancelado."""
    if _TG_STOP.is_set(): return canal, "cancelado", {}, [], None
    if _TG_CFG["pausa"]: time.sleep(random.uniform(0, float(_TG_CFG["pausa"])))
    if canal.startswith("+"): return _tg_scrape_invite(canal, last_id, pages, backfill)
    meta, msgs, via, err = {}, {}, None, None
    jm = _tg_stage_json(canal)
    if jm:
        via = "json"
        for m in jm: msgs[m["id"]] = m
    estado, res, err = _tg_stage_direct(canal)
    if estado == "inactivo" and not msgs:
        if _tg_looks_invite(canal): return _tg_scrape_invite(canal, last_id, pages, backfill)
        return canal, "inactivo", {}, [], None
    if estado == "ok":
        meta = dict(res["meta"])
        for m in res["messages"]: msgs.setdefault(m["id"], m)
        if res["messages"] and not via: via = "directo"
        cur = res["messages"]
        unlimited = int(pages) <= 0
        p = 1
        while cur and (unlimited or p < int(pages)) and not _TG_STOP.is_set():
            min_id = min(m["id"] for m in cur)
            if (not backfill and min_id <= last_id) or min_id <= 1: break
            estado2, res2, _e = _tg_stage_direct(canal, min_id)
            if estado2 != "ok" or not res2["messages"]: break
            nxt = res2["messages"]
            if min(m["id"] for m in nxt) >= min_id: break
            for m in nxt: msgs.setdefault(m["id"], m)
            cur = nxt; p += 1
    if not msgs:
        rm = _tg_stage_rss(canal)
        if rm:
            via = "rss"
            for m in rm: msgs[m["id"]] = m
    meta["via"] = via
    if msgs: return canal, "ok", meta, list(msgs.values()), None
    if estado == "ok": return canal, ("vacio" if res.get("has_info") else "sin_preview"), meta, [], None
    return canal, "error", meta, [], err

_TG_EV_RX = [
    ("created", re.compile(r"^(?:channel|group) created$|^se (?:cre[oó]|ha creado) el (?:canal|grupo)", re.I)),
    ("renamed", re.compile(r"(?:channel|group) name was changed to\s*[«\"“]?(.+?)[»\"”]?$|cambi[oó] el nombre del (?:canal|grupo) a\s*[«\"“]?(.+?)[»\"”]?$", re.I)),
    ("photo", re.compile(r"(?:channel|group) photo (?:updated|deleted)|foto del (?:canal|grupo)", re.I)),
]
_TG_PIN_RX = re.compile(r"^.{0,60}?\b(?:pinned|fij[oó])\b", re.I)

def tg_event_detect(c, canal, text, date):
    """Mensajes de servicio de Telegram -> eventos del canal (creación, renombres, fotos, fijados)."""
    t = (text or "").strip()
    if not t or len(t) > 300: return
    kind, mm = None, None
    for k, rx in _TG_EV_RX:
        mm = rx.search(t)
        if mm: kind = k; break
    if not kind and _TG_PIN_RX.search(t): kind, mm = "pinned", None
    if not kind: return
    c.execute("INSERT OR IGNORE INTO tg_channel_events(username, kind, text, at) VALUES (?,?,?,?)", (canal, kind, t[:200], date))
    if kind == "created" and date:
        c.execute("UPDATE tg_channels SET created_at=CASE WHEN created_at IS NULL OR created_at > ? THEN ? ELSE created_at END "
                  "WHERE username=?", (date, date, canal))
    if kind == "renamed" and mm:
        newname = next((g for g in mm.groups() if g), None)
        if newname: c.execute("INSERT OR IGNORE INTO tg_channel_titles(username, title, seen_at) VALUES (?,?,?)",
                              (canal, newname.strip(), date))

def tg_store(c, canal, status, meta, msgs, err=None, force_group=None):
    """Guarda canal + metadatos + mensajes + menciones + IOCs + eventos. Devuelve nº de mensajes nuevos."""
    gk, gname = force_group if force_group else tg_guess_group(canal)
    if not gk and meta.get("title"): gk, gname = tg_guess_group(meta["title"])      # grupo deducido del título del canal
    now = now_iso()
    c.execute("""INSERT OR IGNORE INTO tg_channels(username, group_key, group_name, status, first_checked)
                 VALUES (?,?,?,?,?)""", (canal, gk, gname, status, now))
    max_id = max([m["id"] for m in msgs], default=0)
    if status == "error":                    # el último intento falló, pero si ya había datos el canal sigue siendo "ok"
        prev = c.execute("SELECT status, n_messages FROM tg_channels WHERE username=?", (canal,)).fetchone()
        if prev and (prev[0] == "ok" or (prev[1] or 0) > 0): status = "ok"
    counters = json.dumps(meta["counters"], ensure_ascii=False) if meta.get("counters") else None
    c.execute("""UPDATE tg_channels SET status=?, last_checked=?, last_error=?,
                 title=COALESCE(?, title), description=COALESCE(?, description),
                 subscribers=COALESCE(?, subscribers), group_key=COALESCE(group_key, ?),
                 group_name=COALESCE(group_name, ?), last_post_id=MAX(last_post_id, ?),
                 handle=COALESCE(?, handle), counters=COALESCE(?, counters), verified=COALESCE(?, verified),
                 photo_url=COALESCE(?, photo_url), channel_id=COALESCE(?, channel_id), via=COALESCE(?, via)
                 WHERE username=?""",
              (status, now, err, meta.get("title"), meta.get("description"), meta.get("subscribers"),
               gk, gname, max_id, meta.get("handle"), counters, meta.get("verified"), meta.get("photo_url"),
               meta.get("channel_id"), meta.get("via"), canal))
    if meta.get("title"):
        c.execute("INSERT OR IGNORE INTO tg_channel_titles(username, title, seen_at) VALUES (?,?,?)",
                  (canal, meta["title"], now))
    new = 0
    known = {r[0].lower() for r in c.execute("SELECT username FROM tg_channels")}
    for m in msgs:
        cur = c.execute("""INSERT OR IGNORE INTO tg_messages
            (channel, msg_id, posted_at, text, views, fwd_from, url, fetched_at) VALUES (?,?,?,?,?,?,?,?)""",
            (canal, m["id"], m.get("date"), m.get("text"), m.get("views"), m.get("fwd"), m.get("url"), now))
        if cur.rowcount != 1: continue
        new += 1; mid = cur.lastrowid
        blob = (m.get("text") or "") + " " + (m.get("fwd") or "")
        c2f, c2ctx = tg_c2_context(m.get("text"))
        mkeys = list(tg_find_groups(blob))
        for fk in mkeys:
            c.execute("INSERT OR IGNORE INTO tg_mentions(message_id, group_key, group_name) VALUES (?,?,?)",
                      (mid, fk, _GI["display"].get(fk, fk)))
        gkl = ([gk] if gk else []) + [k for k in mkeys if k != gk]
        gnl = ([gname] if gname else []) + [_GI["display"].get(k, k) for k in mkeys if k != gk]
        gks = ("|" + "|".join(gkl) + "|") if gkl else ""
        gns = "; ".join(gnl)
        for kind, vals in tg_extract(m.get("text") or "").items():
            for v in vals:
                isnet = kind in ("ip", "domain", "url")
                c.execute("INSERT OR IGNORE INTO tg_iocs(message_id, kind, value, c2, ctx, channel, posted_at, msg_url, msg_ref, groups, gkeys) "
                          "VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                          (mid, kind, v, c2f if isnet else 0, c2ctx if isnet else None, canal, m.get("date"), m.get("url"),
                           m["id"], gns, gks))
        tg_note_discovered(c, canal, m.get("text") or "", known)
        tg_class_insert(c, mid, m.get("text") or "")
        tg_event_detect(c, canal, m.get("text"), m.get("date"))
    c.execute("""UPDATE tg_channels SET n_messages=(SELECT COUNT(*) FROM tg_messages WHERE channel=?),
                 first_post_at=(SELECT MIN(posted_at) FROM tg_messages WHERE channel=?),
                 last_post_at=(SELECT MAX(posted_at) FROM tg_messages WHERE channel=?) WHERE username=?""",
              (canal, canal, canal, canal))
    return new

def tg_import_channels(path=None):
    """Registra TODOS los nombres sin filtrar: la lista (archivo + incluida), las variantes de los que no son un usuario
    válido y los nombres del diccionario. Devuelve (nuevos, nº de nombres de la lista)."""
    lista = tg_load_channels(path)
    c = db_connect(); added = 0
    try:
        have = {(r[0] if r[0].startswith("+") else r[0].lower()) for r in c.execute("SELECT username FROM tg_channels")}
        def ins(name, origen):
            nonlocal added
            k = name if name.startswith("+") else name.lower()
            if k in have: return
            gk, gn = tg_guess_group(name)
            c.execute("INSERT OR IGNORE INTO tg_channels(username, group_key, group_name, status, origen) VALUES (?,?,?, 'pendiente', ?)",
                      (name, gk, gn, origen))
            have.add(k); added += 1
        for ch in lista: ins(ch, "lista")
        for ch in lista:
            if not ch.startswith("+") and not _TG_USER_RX.match(ch):
                for v in tg_username_variants(ch): ins(v, "variante")
        if os.environ.get("OSINT_TG_DICT_TARGETS", "1") != "0":
            for nm in cracker_dict_verbatim():
                if _TG_USER_RX.match(nm): ins(nm, "diccionario")
        c.commit()
    finally:
        c.close()
    return added, len(lista)

def _call_progress(cb, canal, status, new, err, via, retry):
    for args in ((canal, status, new, err, via, retry), (canal, status, new, err, via), (canal, status, new, err)):
        try:
            cb(*args); return
        except TypeError:
            continue
        except Exception:
            return

def tg_update(channels=None, pages=2, workers=4, limit=None, backfill=False, on_progress=None,
              force_all=False, on_start=None, on_note=None):
    """Descarga canales (pasivo). pages<=0: TODAS las páginas; workers<=0: un hilo por canal (la concurrencia real la regula
    _TG_GATE). Los canales con error se reintentan en hasta 2 pasadas más con menos hilos. Prioriza nunca revisados."""
    tg_import_channels()
    tg_ensure_iocs()
    c = db_connect()
    try:
        rows = c.execute("""SELECT username, status, last_post_id, last_checked FROM tg_channels
                            ORDER BY CASE WHEN last_checked IS NULL THEN 0 ELSE 1 END, last_checked ASC""").fetchall()
    finally:
        c.close()
    now = time.time(); todo = []
    wanted = {x.lower() for x in channels} if channels else None
    for r in rows:
        if wanted is not None:
            if r["username"].lower() not in wanted: continue
        elif r["last_checked"] and not force_all:
            try: age = now - datetime.fromisoformat(r["last_checked"]).timestamp()
            except Exception: age = 1e9
            if r["status"] == "sin_preview" and age < 7 * 86400: continue
            if r["status"] == "vacio" and age < 3 * 86400: continue
            if r["status"] == "inactivo" and age < 30 * 86400: continue
            if r["status"] == "invitacion" and age < 7 * 86400: continue
        todo.append((r["username"], int(r["last_post_id"] or 0)))
    if limit: todo = todo[:int(limit)]
    summary = {"canales": len(todo), "ok": 0, "sin_preview": 0, "vacio": 0, "inactivo": 0, "invitacion": 0, "error": 0,
               "mensajes_nuevos": 0}
    if on_start:
        try: on_start(len(todo))
        except Exception: pass
    if not todo: return summary
    def run_pass(items, nthreads, retry):
        errs = []
        _TG_GATE.configure(min(12, nthreads), nthreads)
        with ThreadPoolExecutor(max_workers=max(1, nthreads)) as ex:
            futs = {ex.submit(tg_scrape_channel, u, lid, int(pages), backfill): (u, lid) for u, lid in items}
            c = db_connect()
            try:
                for fut in as_completed(futs):
                    u, lid = futs[fut]
                    try: canal, status, meta, msgs, err = fut.result()
                    except Exception as e: canal, status, meta, msgs, err = u, "error", {}, [], str(e)[:200]
                    if status == "cancelado":
                        summary["cancelado"] = summary.get("cancelado", 0) + 1
                        if on_progress: _call_progress(on_progress, canal, "cancelado", 0, None, None, retry)
                        continue
                    new = tg_store(c, canal, status, meta, msgs, err)
                    c.commit()
                    if retry: summary["error"] = max(0, summary["error"] - 1)
                    summary[status] = summary.get(status, 0) + 1
                    summary["mensajes_nuevos"] += new
                    if status == "error": errs.append((u, lid))
                    if on_progress: _call_progress(on_progress, canal, status, new, err, meta.get("via"), retry)
            finally:
                c.close()
        return errs
    nthreads = len(todo) if int(workers) <= 0 else int(workers)
    try:
        errs = run_pass(todo, nthreads, False)
        for attempt in (1, 2):
            if not errs or _TG_STOP.is_set(): break
            if on_note: on_note("Reintentando " + str(len(errs)) + " canales con error (pasada " + str(attempt + 1) + "/3, con menos hilos)…")
            time.sleep(8)
            errs = run_pass(errs, min(12, len(errs)), True)
    finally:
        _TG_GATE.configure(64, 64)
    return summary

# ---------------------------------------------------------------- escáner en segundo plano (botón del panel)
_TG_STOP = Event()
_TG_JOB_LOCK = Lock()
_TG_JOB = {"running": False, "stop": False, "total": 0, "done": 0, "counts": {}, "vias": {}, "nuevos": 0, "log": [], "results": [],
           "t0": 0.0, "started": None, "finished": None, "params": {}, "last": None, "error": None, "note": ""}
_BASE_CACHE = {"t": 0.0, "v": None}

def _base_stats_cached():
    if _BASE_CACHE["v"] is None or time.time() - _BASE_CACHE["t"] > 8:
        _BASE_CACHE["v"] = tg_stats(); _BASE_CACHE["t"] = time.time()
    return _BASE_CACHE["v"]

def tg_job_state():
    with _TG_JOB_LOCK:
        s = {k: (list(v) if isinstance(v, list) else (dict(v) if isinstance(v, dict) else v)) for k, v in _TG_JOB.items() if k != "results"}
        s["n_results"] = len(_TG_JOB["results"])
    el = (time.time() - s["t0"]) if s["running"] and s["t0"] else 0
    s["elapsed"] = int(el)
    s["eta"] = int(el / s["done"] * (s["total"] - s["done"])) if s["running"] and s["done"] and s["total"] else None
    s["throttle"] = max(0, int(_TG_THROTTLE["until"] - time.time())) if s["running"] else 0
    s["throttle_note"] = _TG_THROTTLE["note"] if s["throttle"] else ""
    s["rotaciones"] = _TG_STATS["rot"]; s["n429"] = _TG_STATS["n429"]
    return s

def tg_job_results(desde=0, limit=2000):
    """Resultados del escaneo a partir de la posición `desde` (el navegador pide solo lo nuevo)."""
    with _TG_JOB_LOCK:
        res = _TG_JOB["results"]
        return res[desde:desde + limit], len(res)

def tg_group_targets(name):
    """Canales de un grupo o nombre: los de la base (por grupo o nombre), los alias del diccionario y las variantes del
    nombre. Los que falten se crean para poder escanearlos. El nombre se usa tal cual."""
    key, display = tg_resolve_group(name)
    sq = norm_name(display).replace(" ", "")
    c = db_connect(); sel = set()
    try:
        have = {}
        for r in c.execute("SELECT username, group_key FROM tg_channels"):
            u = r[0]; have[u if u.startswith("+") else u.lower()] = u
            us = norm_name(u).replace(" ", "")
            if r[1] == key or (len(sq) >= 5 and sq in us): sel.add(u)
        extra = [name.strip()] + list(_GI["members"].get(key, [])) + tg_username_variants(display) + [display]
        for nm in extra:
            nm = (nm or "").strip()
            if not nm or len(nm) > 80 or any(ord(ch) < 32 for ch in nm): continue
            k = nm if nm.startswith("+") else nm.lower()
            if k in have:
                sel.add(have[k]); continue
            if nm == name.strip() or _TG_USER_RX.match(nm):
                c.execute("INSERT OR IGNORE INTO tg_channels(username, group_key, group_name, status, origen) VALUES (?,?,?, 'pendiente', 'busqueda')",
                          (nm, key, display))
                have[k] = nm; sel.add(nm)
        c.commit()
    finally:
        c.close()
    return sorted(sel, key=lambda x: x.lower())

def tg_job_start(pages=0, workers=0, modo="incremental", descubiertos=False, pausa=0.0, grupo=None, targets=None):
    """Escanea TODOS los canales (o solo los de un grupo) en un hilo. pages=0: todas las páginas; workers=0: un hilo por canal."""
    with _TG_JOB_LOCK:
        if _TG_JOB["running"]: return False
        _TG_JOB.update({"running": True, "stop": False, "total": 0, "done": 0, "counts": {}, "vias": {}, "nuevos": 0,
                        "log": [], "results": [], "t0": time.time(), "started": now_iso(), "finished": None, "last": None,
                        "error": None, "note": "Preparando…",
                        "params": {"paginas": pages, "hilos": workers, "modo": modo, "descubiertos": bool(descubiertos),
                                   "pausa": pausa, "grupo": grupo or "", "solo_lista": (modo == "lista")}})
    _TG_STOP.clear(); _TG_CFG["pausa"] = float(pausa or 0); _TG_STATS.update(rot=0, n429=0)
    Thread(target=_tg_job_run, args=(pages, workers, modo, descubiertos, grupo, targets), daemon=True).start()
    Thread(target=_tg_job_watchdog, daemon=True).start()
    return True

def _tg_job_watchdog():
    """Si el sondeo está en marcha y pasa _TG_STALL_SECS sin completar ni un canal, reinicia la compuerta (se desatasca solo)."""
    last, t_last = -1, time.time()
    while True:
        time.sleep(min(10.0, max(0.3, _TG_STALL_SECS / 4)))
        with _TG_JOB_LOCK:
            running, done = _TG_JOB["running"], _TG_JOB["done"]
        if not running: return
        if done != last: last, t_last = done, time.time(); continue
        if time.time() - t_last > _TG_STALL_SECS:
            _TG_GATE.reset(); _TG_THROTTLE["until"] = 0.0
            _TG_THROTTLE["note"] = "Atasco detectado (sin avances durante %d s): se reinició la compuerta de peticiones y sigue sola." % _TG_STALL_SECS
            _TG_STATS["unstick"] = _TG_STATS.get("unstick", 0) + 1
            t_last = time.time()

def tg_job_stop():
    with _TG_JOB_LOCK:
        if not _TG_JOB["running"]: return False
        _TG_JOB["stop"] = True; _TG_JOB["note"] = "Parando… (terminan las peticiones en curso)"
    _TG_STOP.set(); _TG_GATE.wake()
    return True

def _tg_job_run(pages, workers, modo, descubiertos, grupo=None, targets=None):
    def on_start(n):
        with _TG_JOB_LOCK:
            _TG_JOB["total"] = n
            _TG_JOB["note"] = ("Escaneando el grupo «" + grupo + "»: " + str(n) + " canales…") if grupo else ("Escaneando " + str(n) + " canales…")
    def on_note(t):
        with _TG_JOB_LOCK: _TG_JOB["note"] = t
    def on_prog(canal, status, new, err, via=None, retry=False):
        with _TG_JOB_LOCK:
            if retry: _TG_JOB["counts"]["error"] = max(0, _TG_JOB["counts"].get("error", 0) - 1)
            else: _TG_JOB["done"] += 1
            _TG_JOB["counts"][status] = _TG_JOB["counts"].get(status, 0) + 1
            if via: _TG_JOB["vias"][via] = _TG_JOB["vias"].get(via, 0) + 1
            _TG_JOB["nuevos"] += new
            _TG_JOB["log"].append({"canal": canal, "status": status, "nuevos": new, "via": via or "", "err": (err or "")[:80]})
            del _TG_JOB["log"][:-15]
            if len(_TG_JOB["results"]) < 60000:      # lista completa para el panel (un pequeño dict por canal)
                _TG_JOB["results"].append({"c": canal, "s": status, "n": new, "v": via or "", "e": (err or "")[:80]})
    t0 = time.time(); started = now_iso(); summary = None
    try:
        if modo == "lista" and not grupo and targets is None:
            targets = tg_list_targets()
        if targets is not None and not grupo:                 # solo tu lista, o solo los nombres que acabas de añadir
            if not targets:
                on_note("Tu lista está vacía: añade nombres en «Mi lista».")
                summary = {"canales": 0, "ok": 0, "sin_preview": 0, "vacio": 0, "inactivo": 0, "invitacion": 0, "error": 0, "mensajes_nuevos": 0}
            else:
                tg_import_channels()
                summary = tg_update(channels=targets, pages=int(pages), workers=int(workers), limit=None, backfill=False,
                                    force_all=True, on_progress=on_prog, on_start=on_start, on_note=on_note)
        elif modo == "errores" and not grupo:
            targets = tg_error_targets()
            if not targets:
                on_note("No hay canales con error: no hay nada que reintentar.")
                summary = {"canales": 0, "ok": 0, "sin_preview": 0, "vacio": 0, "inactivo": 0, "invitacion": 0, "error": 0, "mensajes_nuevos": 0}
            else:
                summary = tg_update(channels=targets, pages=int(pages), workers=int(workers), limit=None, backfill=False,
                                    force_all=True, on_progress=on_prog, on_start=on_start, on_note=on_note)
        elif grupo:
            targets = tg_group_targets(grupo)
            summary = tg_update(channels=targets, pages=int(pages), workers=int(workers), limit=None, backfill=(modo == "profundo"),
                                force_all=True, on_progress=on_prog, on_start=on_start, on_note=on_note)
            if not _TG_STOP.is_set():
                on_note("Buscando variantes del nombre «" + grupo + "» en Telegram…")
                try:
                    d = tg_discover(grupo, force=True, pages=int(pages), workers=(int(workers) if int(workers) > 0 else 4))
                    summary["variantes_halladas"] = d["encontrados"]; summary["mensajes_nuevos"] += d["mensajes_nuevos"]
                    with _TG_JOB_LOCK: _TG_JOB["nuevos"] += d["mensajes_nuevos"]
                except Exception:
                    pass
        else:
            if descubiertos:
                moved = tg_promote_discovered(0)
                on_note(str(moved) + " canales citados añadidos. Preparando…")
            tg_import_channels()
            summary = tg_update(pages=int(pages), workers=int(workers), limit=None, backfill=(modo == "profundo"),
                                force_all=(modo in ("forzar", "profundo")), on_progress=on_prog, on_start=on_start, on_note=on_note)
        with _TG_JOB_LOCK: _TG_JOB["last"] = summary
    except Exception as e:
        with _TG_JOB_LOCK: _TG_JOB["error"] = str(e)[:300]
    finally:
        with _TG_JOB_LOCK:
            _TG_JOB["running"] = False; _TG_JOB["finished"] = now_iso()
            _TG_JOB["note"] = "Cancelado" if _TG_JOB["stop"] else ("Error" if _TG_JOB["error"] else "Terminado")
            snap = (dict(_TG_JOB["counts"]), _TG_JOB["total"], _TG_JOB["nuevos"], dict(_TG_JOB["params"]))
        try:
            c = db_connect()
            c.execute("INSERT INTO tg_scans(started, finished, modo, total, ok, errores, nuevos, segundos, params) VALUES (?,?,?,?,?,?,?,?,?)",
                      (started, now_iso(), ("grupo: " + grupo) if grupo else modo, snap[1], snap[0].get("ok", 0), snap[0].get("error", 0),
                       snap[2], int(time.time() - t0), json.dumps(snap[3])))
            c.commit(); c.close()
        except Exception:
            pass
        _TG_STOP.clear(); _BASE_CACHE["v"] = None

def _list_expand(names, include_variants=True):
    """Nombres + (opcional) variantes de usuario de los que no son un usuario válido, sin duplicados."""
    out, seen = [], set()
    def add(n):
        k = n if n.startswith("+") else n.lower()
        if k not in seen: seen.add(k); out.append(n)
    for ch in names:
        add(ch)
        if include_variants and not ch.startswith("+") and not _TG_USER_RX.match(ch):
            for v in tg_username_variants(ch): add(v)
    return out

def tg_list_targets(include_variants=True):
    """SOLO tu lista (tg_channels.txt + la incluida en el programa), sin diccionario ni canales citados en mensajes."""
    return _list_expand(tg_load_channels(), include_variants)

_LIST_BAD_RX = re.compile(r"[\x00-\x1f\x7f]")

def tg_list_add(text):
    """Añade nombres a tg_channels.txt (uno por línea, o separados por comas o ;). Devuelve (añadidos, ya_estaban, descartados)."""
    existing = {(x if x.startswith("+") else x.lower()) for x in tg_load_channels()}
    nuevos, ya, mal = [], [], []
    for item in re.split(r"[\n\r,;]+", text or ""):
        sname = re.sub(r"^(?:https?://)?(?:www\.)?(?:t|telegram)\.me/(?:s/)?", "", item.strip(), flags=re.I).replace("@", "").strip()
        if not sname or sname.startswith("#"): continue
        if len(sname) > 80 or _LIST_BAD_RX.search(sname): mal.append(item.strip()[:40]); continue
        k = sname if sname.startswith("+") else sname.lower()
        if k in existing: ya.append(sname); continue
        existing.add(k); nuevos.append(sname)
        if len(nuevos) >= 1000: break
    if nuevos:
        fp = TG_CHANNELS_PATH
        new_file = not os.path.exists(fp)
        need_nl = False
        if not new_file:
            with open(fp, "rb") as f:
                f.seek(0, os.SEEK_END)
                if f.tell():
                    f.seek(-1, os.SEEK_END); need_nl = f.read(1) not in (b"\n", b"\r")
        with open(fp, "a", encoding="utf-8") as f:
            if new_file:
                f.write("# tg_channels.txt — un canal por línea: usuario, @usuario, t.me/usuario o +invitación.\n"
                        "# Las líneas que empiezan por # se ignoran. Lo que añadas aquí se suma a la lista incluida en el programa.\n")
            elif need_nl:
                f.write("\n")
            f.write("\n".join(nuevos) + "\n")
        try: _LIST_INFO["v"] = None
        except NameError: pass
        tg_import_channels()
    return nuevos, ya, mal

def tg_scan_plan():
    """Cuántos canales escaneará cada modo y cuántos se saltan (mismas reglas que tg_update en modo incremental)."""
    c = db_connect()
    try: rows = c.execute("SELECT status, last_checked FROM tg_channels").fetchall()
    finally: c.close()
    now, skip = time.time(), Counter()
    for r in rows:
        if not r["last_checked"]: continue
        try: age = now - datetime.fromisoformat(r["last_checked"]).timestamp()
        except Exception: continue
        st = r["status"]
        if (st == "sin_preview" and age < 7 * 86400) or (st == "vacio" and age < 3 * 86400) or (st == "inactivo" and age < 30 * 86400) or (st == "invitacion" and age < 7 * 86400):
            skip[st] += 1
    return {"total": len(rows), "incremental": len(rows) - sum(skip.values()), "skip": dict(skip)}

def tg_error_targets():
    c = db_connect()
    try: return [r[0] for r in c.execute("SELECT username FROM tg_channels WHERE status='error'")]
    finally: c.close()

def tg_error_breakdown(limit=5):
    """Motivos más frecuentes de los canales en error (con el texto normalizado para poder agruparlos)."""
    c = db_connect()
    try: rows = [r[0] for r in c.execute("SELECT last_error FROM tg_channels WHERE status='error'")]
    finally: c.close()
    cnt = Counter()
    for e in rows:
        m = re.sub(r"/s/[^\s?'\")]+", "/s/…", e or "sin motivo guardado")
        m = re.sub(r"0x[0-9a-fA-F]+", "0x…", m)
        cnt[m[:80]] += 1
    return cnt.most_common(limit)

def tg_stats():
    c = db_connect()
    try:
        st = {r[0]: r[1] for r in c.execute("SELECT status, COUNT(*) FROM tg_channels GROUP BY status")}
        return {"canales": sum(st.values()), "por_estado": st,
                "mensajes": c.execute("SELECT COUNT(*) FROM tg_messages").fetchone()[0],
                "menciones": c.execute("SELECT COUNT(*) FROM tg_mentions").fetchone()[0],
                "iocs": c.execute("SELECT COUNT(*) FROM tg_iocs").fetchone()[0],
                "desde": c.execute("SELECT MIN(posted_at) FROM tg_messages").fetchone()[0],
                "hasta": c.execute("SELECT MAX(posted_at) FROM tg_messages").fetchone()[0]}
    finally:
        c.close()

# ---------------------------------------------------------------- datos de Andrómeda (SOLO LECTURA)
_ANDRO_FILES = ["historico_grupos_ips.json", "ips_denunciadas_grupos.json",
                "grupos_detectados_andromeda.json", "eventos.json"]

def andromeda_group_data(display, key, max_samples=3, max_items=300000):
    """Busca el grupo en los JSON de Andrómeda. Solo lectura. Devuelve {archivo: {n, ips, samples}}."""
    out = {}
    if not os.path.isdir(ANDROMEDA_DIR): return out
    needles = {n for n in (key, norm_name(display).replace(" ", "")) if n and len(n) >= 5}
    if not needles: return out
    def hit(obj):
        s = norm_name(json.dumps(obj, ensure_ascii=False, default=str)).replace(" ", "")
        return any(n in s for n in needles)
    for fn in _ANDRO_FILES:
        p = os.path.join(ANDROMEDA_DIR, fn)
        try:
            if not os.path.isfile(p) or os.path.getsize(p) > 200 * 1024 * 1024: continue
            with open(p, "r", encoding="utf-8", errors="replace") as f: data = json.load(f)
        except Exception:
            continue
        hits = []
        if isinstance(data, dict):
            for k, v in data.items():
                if any(n in norm_name(str(k)).replace(" ", "") for n in needles):
                    hits.append({k: v})
                elif isinstance(v, list):
                    for it in v[:max_items]:
                        if hit(it): hits.append(it)
        elif isinstance(data, list):
            for it in data[:max_items]:
                if hit(it): hits.append(it)
        if not hits: continue
        ips = set()
        for h in hits[:2000]:
            for ip in _RX_IP4.findall(json.dumps(h, ensure_ascii=False, default=str)):
                ips.add(ip)
        out[fn] = {"n": len(hits), "ips": sorted(ips)[:60], "n_ips": len(ips),
                   "samples": [truncate(json.dumps(h, ensure_ascii=False, default=str), 220) for h in hits[:max_samples]]}
    return out

# ---------------------------------------------------------------- historia de un grupo
# ---------------------------------------------------------------- canales citados (snowball pasivo)
_TG_REF_RX = re.compile(r"(?:(?:t|telegram)\.me/|(?<![\w.])@)([A-Za-z][A-Za-z0-9_]{4,31})\b")
_TG_REF_SKIP = {"s", "joinchat", "share", "addstickers", "proxy", "socks", "login", "iv", "setlanguage"}

def tg_note_discovered(c, canal, text, known):
    """Anota @usuarios y t.me/usuario citados en mensajes (candidatos a revisar, sin leerlos aún)."""
    if not text: return
    seen = set()
    for u in _TG_REF_RX.findall(text):
        lu = u.lower()
        if lu in seen or lu == canal.lower() or lu in _TG_REF_SKIP or lu.endswith("bot") or lu in known: continue
        seen.add(lu)
        c.execute("""INSERT INTO tg_discovered(username, found_in, first_seen, n_refs) VALUES (?,?,?,1)
                     ON CONFLICT(username) DO UPDATE SET n_refs = n_refs + 1""", (lu, canal, now_iso()))

def tg_promote_discovered(n=0):
    """Mueve a la lista de canales (pendientes) los n canales más citados. Devuelve cuántos."""
    c = db_connect(); moved = 0
    try:
        lim = int(n or 0)
        rows = c.execute("SELECT username FROM tg_discovered ORDER BY n_refs DESC" + (" LIMIT ?" if lim > 0 else ""),
                         ((lim,) if lim > 0 else ())).fetchall()
        for r in rows:
            u = r[0]
            if not _TG_USER_RX.match(u): continue
            gk, gname = tg_guess_group(u)
            cur = c.execute("INSERT OR IGNORE INTO tg_channels(username, group_key, group_name, status) VALUES (?,?,?, 'pendiente')",
                            (u, gk, gname))
            moved += cur.rowcount
            c.execute("DELETE FROM tg_discovered WHERE username=?", (u,))
        c.commit()
    finally:
        c.close()
    return moved

# ---------------------------------------------------------------- descubrimiento por nombre (pasivo)
_TG_SUFFIXES = ["", "_official", "official", "_team", "team", "_chat", "chat", "_channel", "channel",
                "_news", "news", "_reserve", "_backup", "_ch", "_group", "group", "_hack", "_cyber", "_en"]

def tg_candidates(name, max_n=8, deep=False):
    """Usernames de canal probables para un nombre de grupo (alias del diccionario + variantes x sufijos)."""
    _ensure_group_index()
    words = norm_name(name).split()
    if not words: return []
    sq = "".join(words)
    key, display = tg_resolve_group(name)
    raw = re.sub(r"[^A-Za-z0-9_]+", "", strip_accents(name))
    bases = []
    for b in (raw, sq, "_".join(words), raw.lower()):
        if b and b not in bases: bases.append(b)
    cands = []
    for m in _GI["members"].get(key, [])[:25]:
        cands.append(re.sub(r"[^A-Za-z0-9_]+", "", strip_accents(m)))
    for b in bases:
        cands.append(b)                       # solo variantes del nombre (sin sufijos inventados)
    if deep:
        for suf in _TG_SUFFIXES[1:]:
            for b in bases[:3]:
                cands.append(b + suf)
    c = db_connect()
    try:
        done = {r[0].lower(): (r[1], r[2]) for r in c.execute("SELECT username, status, last_checked FROM tg_channels")}
    finally:
        c.close()
    out, seen = [], set()
    for u in cands:
        lu = u.lower()
        if lu in seen or not _TG_USER_RX.match(u): continue
        seen.add(lu)
        st = done.get(lu)
        if st and st[1] and st[0] in ("ok", "vacio", "sin_preview"): continue   # ya revisado
        out.append(u)
        if len(out) >= max_n: break
    return out

def _tg_verify(display, canal, meta, msgs):
    """¿Parece realmente un canal de ese grupo? (nombre de usuario, título, descripción o mensajes)."""
    sq = norm_name(display).replace(" ", "")
    cs = norm_name(canal).replace(" ", "")
    if len(sq) >= 5 and sq in cs: return True
    blob = f"{meta.get('title', '')} {meta.get('description', '')}"
    if match_words(display, blob): return True
    return any(match_words(display, (m.get("text") or "")) for m in msgs[:15])

def tg_discover(name, max_probe=12, pages=0, workers=4, force=False):
    """Busca de forma PASIVA canales públicos de un grupo por su nombre. Solo guarda los verificados."""
    key, display = tg_resolve_group(name)
    summary = {"grupo": display, "key": key, "probados": 0, "encontrados": 0,
               "mensajes_nuevos": 0, "canales": [], "omitido": False}
    c = db_connect()
    try:
        if not force:
            r = c.execute("SELECT probed_at FROM tg_probes WHERE group_key=? ORDER BY id DESC LIMIT 1", (key,)).fetchone()
            if r:
                try: age = time.time() - datetime.fromisoformat(r[0]).timestamp()
                except Exception: age = 1e9
                if age < 86400:
                    summary["omitido"] = True
                    return summary
        pending = [(r["username"], int(r["last_post_id"] or 0)) for r in c.execute(
            "SELECT username, last_post_id FROM tg_channels WHERE group_key=? AND (last_checked IS NULL OR status='pendiente')", (key,))]
        known = {r[0].lower() for r in c.execute("SELECT username FROM tg_channels")}
        sqk = norm_name(display).replace(" ", "")
        disc = []
        if len(sqk) >= 5:
            disc = [r[0] for r in c.execute(
                "SELECT username FROM tg_discovered WHERE REPLACE(username,'_','') LIKE ? ORDER BY n_refs DESC LIMIT 8", (f"%{sqk}%",))]
    finally:
        c.close()
    trusted = {u.lower() for u, _ in pending}
    todo = list(pending)
    seen = set(trusted)
    extras = []
    for u in tg_candidates(name, max_n=max_probe) + [d for d in disc if d not in known]:
        if u.lower() in seen or not _TG_USER_RX.match(u): continue
        seen.add(u.lower()); extras.append((u, 0))
    todo += extras[:max(1, int(max_probe))]
    summary["probados"] = len(todo)
    if todo:
        with ThreadPoolExecutor(max_workers=max(1, int(workers))) as ex:
            futs = [ex.submit(tg_scrape_channel, u, lid, pages, False) for u, lid in todo]
            c = db_connect()
            try:
                for fut in as_completed(futs):
                    try: canal, status, meta, msgs, err = fut.result()
                    except Exception: continue
                    if canal.lower() in trusted:
                        new = tg_store(c, canal, status, meta, msgs, err, force_group=(key, display))
                    elif status == "ok" and _tg_verify(display, canal, meta, msgs):
                        new = tg_store(c, canal, status, meta, msgs, err, force_group=(key, display))
                        c.execute("DELETE FROM tg_discovered WHERE username=?", (canal.lower(),))
                    else:
                        continue
                    c.commit()
                    if status == "ok":
                        summary["encontrados"] += 1
                        summary["mensajes_nuevos"] += new
                        summary["canales"].append({"username": canal, "mensajes": len(msgs), "nuevos": new})
            finally:
                c.close()
    c = db_connect()
    try:
        c.execute("INSERT INTO tg_probes(group_key, probed_at, n_probed, n_found) VALUES (?,?,?,?)",
                  (key, now_iso(), summary["probados"], summary["encontrados"]))
        c.commit()
    finally:
        c.close()
    return summary

def tg_local_evidence(query, limit=25):
    """Evidencias de Telegram (BD local) para una consulta: canales del grupo + mensajes que lo nombran."""
    key, display = tg_resolve_group(query)
    out = []
    c = db_connect()
    try:
        for ch in c.execute("SELECT username, title, subscribers, n_messages FROM tg_channels WHERE group_key=? "
                            "AND status='ok' ORDER BY n_messages DESC LIMIT 10", (key,)):
            out.append({"name": f"@{ch['username']}", "type": "unknown",
                        "description": f"Canal público de Telegram · {ch['n_messages']} mensajes guardados",
                        "url": f"https://t.me/s/{ch['username']}",
                        "title": f"Telegram · canal @{ch['username']} · subs: {ch['subscribers'] or '?'}",
                        "snippet": truncate(ch["title"] or "", 200)})
        rows = c.execute(
            "SELECT DISTINCT m.id, m.channel, m.posted_at, m.text, m.url FROM tg_messages m "
            "LEFT JOIN tg_channels ch ON ch.username=m.channel LEFT JOIN tg_mentions g ON g.message_id=m.id "
            "WHERE ch.group_key=? OR g.group_key=? OR m.text LIKE ? ORDER BY m.posted_at DESC LIMIT ?",
            (key, key, f"%{query.strip()}%", int(limit))).fetchall()
    finally:
        c.close()
    for r in rows:
        txt = r["text"] or ""
        out.append({"name": truncate(txt, 140), "type": "unknown", "description": truncate(txt, 300),
                    "url": r["url"] or "", "title": f"Telegram · @{r['channel']} · {(r['posted_at'] or '')[:10]}",
                    "snippet": truncate(txt, 300)})
    return out

def _kind_of_name(n):
    k = _NAME_KIND_CACHE.get(n)
    if k is None:
        k = classify_cyber(n)
        if k == "otros": k = "grupos"       # los nombres de esta lista son grupos/crackers
        _NAME_KIND_CACHE[n] = k
    return k

_NAME_KIND_CACHE = {}

def tg_all_group_names():
    """Todos los grupos conocidos (diccionario + BD) con su tipo y actividad en Telegram."""
    _ensure_group_index()
    names = {}
    for fk, d in _GI["display"].items(): names.setdefault(fk, d)
    ov = dict(tg_groups_overview(5000))
    for fk, d in ov.items(): names.setdefault(fk, d["display"])
    out = []
    for fk, d in names.items():
        o = ov.get(fk, {})
        out.append({"key": fk, "display": d, "kind": _kind_of_name(d), "canales": o.get("canales", 0),
                    "propios": o.get("propios", 0), "menciones": o.get("menciones", 0)})
    out.sort(key=lambda x: (-(x["propios"] + x["menciones"]), x["display"].lower()))
    return out

def tg_global_charts():
    c = db_connect()
    try:
        q = lambda sql: [(r[0], r[1]) for r in c.execute(sql)]
        return {
            "monthly": q("SELECT substr(posted_at,1,7) m, COUNT(*) FROM tg_messages WHERE posted_at IS NOT NULL GROUP BY m ORDER BY m"),
            "countries": q("SELECT value, COUNT(*) n FROM tg_iocs WHERE kind='country' GROUP BY value ORDER BY n DESC LIMIT 10"),
            "hashtags": q("SELECT value, COUNT(*) n FROM tg_iocs WHERE kind='hashtag' GROUP BY value ORDER BY n DESC LIMIT 10"),
            "domains": q("SELECT value, COUNT(*) n FROM tg_iocs WHERE kind='domain' GROUP BY value ORDER BY n DESC LIMIT 10"),
        }
    finally:
        c.close()

# ---------------------------------------------------------------- clasificación estilo Andrómeda
# Listas copiadas de Batcueva (RANSOMWARE_NAMES, BOTNET_NAMES, PALABRAS_SALUD, PALABRAS_ENERGIA).
# La lógica replica detectar_contextual() + clasificar_tipo_ataque() de Andrómeda.
_AND_RANSOM = [
    'Ailock', 'Akira', 'ALPHV', 'BlackCat', 'Arkana Security', 'Belsen Group', 'Black Basta', 'Clop',
    'CrazyHunter', 'Cs-137', 'D0Glun', 'GD LockerSec', 'Kairos', 'Kairos V2', 'Linkc', 'LockBit',
    'LockBit 3.0', 'Medusa', 'NightSpire', 'NoEscape', 'Ox Thief', 'RansomHub', 'Rhysida', 'Royal',
    'BlackSuit', 'Run Some Wares', 'SECP0', 'Sonshi', 'VanHelsing', 'WarLock', 'Weaxor', 'Conti', 'REvil',
    'DarkSide', 'LockBit Gang', 'BlackBasta', 'Royal Ransomware', 'Monti', 'WannaCry', 'Petya', 'NotPetya',
    'BadRabbit', 'Ryuk', 'Sodinokibi', 'Maze', 'DoppelPaymer', 'RagnarLocker', 'Egregor', 'Hive',
    'AvosLocker', 'Cuba', 'Quantum', 'Vice Society', 'IceFire', 'BianLian', 'MalasLocker', 'DarkAngels',
    'Crytox', 'MoneyMessage', 'Snatch', 'LV', 'Mallox', 'TargetCompany', 'Cerber', 'CryptXXX',
    'TeslaCrypt', 'ZCrypt', 'Jigsaw', 'GandCrab', 'Phobos', 'Dharma', 'Crysis', 'GlobeImposter', 'Satan',
    'Locky', 'SamSam', 'CryptoLocker', 'Brain', 'Creeeper', 'Anna Kournikova',
]
_AND_BOTNET = [
    'Aeternum', 'Aisuru', 'KadNap', 'Kimwolf', 'Masjesu', 'Mirai', 'Quad7', 'RondoDox', 'ShadowV2',
    'Gafgyt', 'Kaiji', 'Miori', 'Hailbot', 'Xorbot', 'Killnet', 'NoName057', 'DarkStorm', 'RootSec',
    'Coup', 'Electus', 'BotnetKingdom', 'CI Army', 'EmergingThreats', 'Firehol', 'GreenSnow', 'MaxMind',
    'Feodo', 'AlienVault', 'Dridex', 'Emotet', 'KillnetExtra', 'DarkStormTeam', 'Mozi', 'IoTroop',
    'Persirai', 'Reaper', 'Bashlite', 'Lizkebab', 'Torii', 'VPNFilter', 'Hide and Seek', 'Hajime',
    'BrickerBot', 'Chimay Red', 'Remaiten', 'Tsunami', 'Ayiyi', 'Mayhem', 'Moose', 'Ruby', 'Wifatch',
    'Carna', 'Computerant', 'Procnet', 'JenX', 'Mettle', 'Rippr', 'Sality', 'Virut', 'Kelihos',
    'ZeroAccess', 'Gameover Zeus', 'Pushdo', 'Cutwail', 'Dark Nexus', 'Mylo', 'Lemon Duck', 'Purple Fox',
    'Black Lotus', 'Spicy', 'FritzFrog', 'DarkRadiation', 'Hiatus', 'Mylobot', 'Trickbot', 'Qakbot',
    'Pinkslipbot', 'Emotet', 'Dridex', 'Ursnif', 'IcedID', 'Bumblebee', 'Latrodectus', 'Pikabot',
]
_AND_SALUD = [
    'ciberataque', 'ataque informático', 'ransomware', 'secuestro de datos', 'brecha de seguridad',
    'filtración de datos', 'acceso no autorizado', 'compromiso de datos', 'exfiltración',
    'datos médicos expuestos', 'pacientes afectados', 'sistema caído', 'servicios suspendidos',
    'ataque a hospital', 'ciberataque a hospital', 'hospital bajo ataque', 'historiales clínicos',
    'expedientes médicos', 'informes de pacientes', 'datos sensibles', 'información sanitaria',
    'historias clínicas', 'pruebas diagnósticas', 'resultados de laboratorio', 'recetas médicas',
    'tratamientos', 'diagnósticos', 'intervenciones quirúrgicas', 'datos de pacientes',
    'información médica', 'sistema hospitalario', 'red hospitalaria', 'plataforma clínica',
    'archivo médico', 'base de datos de pacientes', 'software sanitario', 'aplicación médica',
    'sistema de gestión hospitalaria', 'cyberattack', 'ransomware attack', 'data breach',
    'patient data exposed', 'medical records leak', 'hospital cyberattack',
    'healthcare system compromised', 'patient information stolen', 'hospital network down',
    'healthcare ransomware', 'кибератака на больницу', 'вымогатель', 'утечка данных пациентов',
    'атака на больницу', 'система здравоохранения', 'взлом больницы',
]
_AND_ENERGIA = [
    'nuclear power plant', 'nuclear plant', 'atomic station', 'central nuclear', 'electric grid',
    'power grid', 'red eléctrica', 'substation', 'subestación', 'power plant', 'central eléctrica',
    'hydroelectric', 'energy infrastructure', 'grid attack', 'ataque a la red', 'electricity',
    'electric system', 'nuclear facility', 'instalación nuclear', 'reactor', 'atomic reactor', 'blackout',
    'apagón', 'energy crisis', 'crisis energética', 'атомная электростанция', 'АЭС', 'электросеть',
    'подстанция', 'энергосистема', 'محطة نووية', 'شبكة كهربائية', 'محطة طاقة', 'nuclear reactor',
    'reactor nuclear', 'power station', 'central eléctrica', 'high voltage', 'alta tensión', 'transformer',
    'transformador', 'grid disruption', 'interrupción de red', 'energy sabotage', 'sabotaje energético',
    'чернобыль', 'chernobyl', 'fukushima', 'three mile island', 'electrical substation',
    'subestación eléctrica', 'smart grid', 'red inteligente',
]

_AND_CLAVE = [
    "ransomware", "ddos", "ataque", "hack", "breach", "malware", "botnet", "exploit",
    "vulnerabilidad", "cyber", "ciberataque", "data leak", "security breach", "compromised",
    "phishing", "troyano", "backdoor", "zero-day", "ransom", "lockbit", "conti", "killnet",
    "noname", "darkstorm", "rootsec", "coup", "electus", "botnetkingdom",
]

def _name_rx(names):
    alts = sorted({n.lower() for n in names if n.strip()}, key=len, reverse=True)
    return re.compile(r"(?<!\w)(?:" + "|".join(re.escape(a) for a in alts) + r")(?!\w)")

_RX_AND_RANSOM = _name_rx(_AND_RANSOM)
_RX_AND_BOTNET = _name_rx(_AND_BOTNET)

def _tg_tipo(t):
    """Tipo de ataque (mismo orden de reglas que clasificar_tipo_ataque de Andrómeda)."""
    if any(p in t for p in ["ddos", "denegación de servicio", "denegacion de servicio", "denial of service",
                            "layer 7 attack", "layer7", "flood attack", "ataque de saturación", "caída del sitio",
                            "sitio caído", "killnet", "noname057", "noname05716", "darkstorm", "anonymous sudan",
                            "rootsec", "mysterious team bangladesh", "usercyber"]): return "ddos"
    if _RX_AND_RANSOM.search(t) or "ransomware" in t or "ransom" in t: return "ransomware"
    if "phishing" in t or "vhishing" in t or "smishing" in t: return "phishing"
    if any(p in t for p in ["bruteforce", "brute force", "brute-force", "fuerza bruta"]): return "bruteforce"
    if any(p in t for p in ["malware", "troyano", "trojan", "backdoor", "gusano", "worm"]): return "malware"
    if _RX_AND_BOTNET.search(t) or "botnet" in t or "mirai" in t or "gafgyt" in t: return "botnet"
    if any(p in t for p in ["escaneo", "escaneo masivo", "port scan", "scanning", "nmap",
                            "reconocimiento de red", "vulnerability scan"]): return "escaneo"
    if any(p in t for p in ["breach", "filtración", "filtracion", "data leak", "leaked database",
                            "dump de datos", "base de datos filtrada"]): return "filtración"
    if any(p in t for p in ["exploit", "zero-day", "zero day", "vulnerabilidad", "cve-"]): return "exploit"
    if any(p in t for p in ["infraestructura crítica", "infraestructura critica", "critical infrastructure",
                            "red eléctrica", "red electrica", "power grid"]): return "infraestructura_critica"
    if any(p in t for p in ["gobierno", "government", "ministerio", ".gov"]): return "gobierno"
    if any(p in t for p in ["militar", "military", "ejército", "ejercito", "defensa", "defense"]): return "militar"
    if any(p in t for p in ["hackeo", "hack", "compromised", "intrusión", "intrusion"]): return "hackeo"
    return "ataque"

def tg_classify(text):
    """-> (tipo, salud, palabras_salud, energia, palabras_energia). Sin palabras clave: 'conversacion'."""
    t = (text or "").lower()
    if not any(p in t for p in _AND_CLAVE): return "conversacion", False, [], False, []
    ps = [p for p in _AND_SALUD if p in t]
    pe = [p for p in _AND_ENERGIA if p in t]
    return _tg_tipo(t), bool(ps), ps[:8], bool(pe), pe[:8]

MSG_TIPOS = {
    "ddos": ("DDoS", "#facc15", "💀"), "botnet": ("Botnet", "#22d3ee", "💀"),
    "ransomware": ("Ransomware", "#ef4444", "🦠"), "malware": ("Malware", "#fb923c", "👾"),
    "phishing": ("Phishing", "#f472b6", "🎣"), "bruteforce": ("Fuerza bruta", "#fb7185", "🔨"),
    "escaneo": ("Escaneo", "#60a5fa", "📡"), "filtración": ("Filtración", "#c084fc", "📂"),
    "exploit": ("Exploit", "#f97316", "💣"), "infraestructura_critica": ("Infra. crítica", "#ef4444", "🏭"),
    "gobierno": ("Gobierno", "#a3e635", "🏛"), "militar": ("Militar", "#84cc16", "🎖"),
    "hackeo": ("Hackeo", "#94a3b8", "🔓"), "ataque": ("Ataque", "#facc15", "⚠"),
    "conversacion": ("Conversación", "#64748b", "💬"),
}

def tg_class_insert(c, mid, text):
    tipo, salud, ps, energia, pe = tg_classify(text)
    c.execute("INSERT OR IGNORE INTO tg_msg_class(message_id, tipo, salud, energia, palabras) VALUES (?,?,?,?,?)",
              (mid, tipo, int(salud), int(energia), json.dumps({"salud": ps, "energia": pe}, ensure_ascii=False)))

_CLASS_DONE = [False]

def tg_ensure_class(batch=200000):
    """Clasifica (una vez por ejecución) los mensajes que aún no lo estén y recupera eventos de canal antiguos."""
    if _CLASS_DONE[0]: return 0
    c = db_connect()
    try:
        rows = c.execute("SELECT m.id, m.text FROM tg_messages m LEFT JOIN tg_msg_class k ON k.message_id=m.id "
                         "WHERE k.message_id IS NULL LIMIT ?", (int(batch),)).fetchall()
        for r in rows: tg_class_insert(c, r["id"], r["text"] or "")
        for r in c.execute("SELECT channel, posted_at, text FROM tg_messages WHERE length(text) <= 300 AND "
                           "(text LIKE '%created%' OR text LIKE '%name was changed%' OR text LIKE '%photo%' OR text LIKE '%pinned%' "
                           "OR text LIKE '%creó%' OR text LIKE '%fijó%')").fetchall():
            tg_event_detect(c, r["channel"], r["text"], r["posted_at"])
        c.commit()
        if len(rows) < int(batch): _CLASS_DONE[0] = True
        return len(rows)
    finally:
        c.close()

# ---------------------------------------------------------------- consultas de mensajes
# Caché de consultas pesadas del panel: válida mientras el archivo de la base (y su WAL) no cambie y como
# mucho _QCACHE_TTL segundos. Cualquier escritura (escaneo, borrado, otro proceso) cambia la "huella".
_QCACHE = {}
_QCACHE_LOCK = Lock()
_QCACHE_TTL = 15

def _db_stamp():
    out = []
    for pth in (DB_PATH, DB_PATH + "-wal"):
        try:
            st = os.stat(pth); out.append((st.st_mtime_ns, st.st_size))
        except OSError:
            out.append(None)
    return tuple(out)

def qcached(name, key, fn, ttl=None):
    ttl = _QCACHE_TTL if ttl is None else ttl
    k = (name, json.dumps(key, sort_keys=True, default=str))
    stamp = _db_stamp(); now = time.time()
    with _QCACHE_LOCK:
        hit = _QCACHE.get(k)
        if hit and hit[0] == stamp and now - hit[1] < ttl:
            return copy.deepcopy(hit[2])
    val = fn()
    with _QCACHE_LOCK:
        if len(_QCACHE) > 200: _QCACHE.clear()
        _QCACHE[k] = (stamp, now, copy.deepcopy(val))
    return val

_TG_FROM = ("FROM tg_messages m LEFT JOIN tg_channels ch ON ch.username=m.channel "
            "LEFT JOIN tg_msg_class k ON k.message_id=m.id ")

def _tg_cutoff(days):
    return datetime.fromtimestamp(time.time() - float(days) * 86400, timezone.utc).isoformat()

def _and(where, cond):
    return (where + " AND " + cond) if where else (" WHERE " + cond)

_LANG_FILTERS = {
    "otro": ("🈶 Cualquier alfabeto no latino", [(0x4E00, 0x9FFF), (0x3400, 0x4DBF), (0x3040, 0x30FF), (0xAC00, 0xD7AF), (0x0400, 0x04FF),
                                                 (0x0600, 0x06FF), (0x0750, 0x077F), (0x0590, 0x05FF), (0x0E00, 0x0E7F), (0x0900, 0x097F)]),
    "zh": ("中文 / 日本語 Chino y japonés", [(0x4E00, 0x9FFF), (0x3400, 0x4DBF), (0x3040, 0x30FF)]),
    "ko": ("한국어 Coreano", [(0xAC00, 0xD7AF)]),
    "ru": ("Русский Ruso (cirílico)", [(0x0400, 0x04FF)]),
    "ar": ("العربية Árabe / persa", [(0x0600, 0x06FF), (0x0750, 0x077F)]),
}

def _lang_glob(code):
    return "*[" + "".join(chr(a) + "-" + chr(b) for a, b in _LANG_FILTERS[code][1]) + "]*"

def _tg_where(f, include_group=True):
    w, a = [], []
    g = (f.get("grupo") or "").strip()
    if include_group and g:
        key, display = tg_resolve_group(g)
        cond = "ch.group_key=? OR m.id IN (SELECT message_id FROM tg_mentions WHERE group_key=?)"
        args = [key, key]
        if key not in _GI["display"] and len(display.strip()) >= 4:
            cond += " OR m.text LIKE ?"; args.append(f"%{display.strip()}%")
        w.append("(" + cond + ")"); a += args
    if f.get("canal"): w.append("lower(m.channel)=?"); a.append(f["canal"].lstrip("@").lower())
    if f.get("tipo"): w.append("k.tipo=?"); a.append(f["tipo"])
    if f.get("idioma") in _LANG_FILTERS: w.append("m.text GLOB ?"); a.append(_lang_glob(f["idioma"]))
    if f.get("q"): w.append("m.text LIKE ?"); a.append(f"%{f['q']}%")
    if f.get("days"): w.append("m.posted_at >= ?"); a.append(_tg_cutoff(f["days"]))
    if f.get("salud"): w.append("k.salud=1")
    if f.get("energia"): w.append("k.energia=1")
    return ((" WHERE " + " AND ".join(w)) if w else ""), a

def tg_feed_query(f, limit=50, offset=0):
    """Mensajes filtrados (más recientes primero) con grupos, IOCs y clasificación. -> (filas, total)."""
    tg_ensure_class()
    where, args = _tg_where(f)
    c = db_connect()
    try:
        total = c.execute("SELECT COUNT(*) " + _TG_FROM + where, args).fetchone()[0]
        rows = [dict(r) for r in c.execute(
            "SELECT m.id, m.channel, m.msg_id, m.posted_at, m.text, m.views, m.fwd_from, m.url, "
            "ch.group_name AS canal_grupo, ch.subscribers, k.tipo, k.salud, k.energia, k.palabras "
            + _TG_FROM + where + " ORDER BY m.posted_at DESC, m.id DESC LIMIT ? OFFSET ?",
            args + [int(limit), int(offset)])]
        ids = [r["id"] for r in rows]
        groups, iocs = {}, {}
        if ids:
            q = ",".join("?" * len(ids))
            for r in c.execute(f"SELECT message_id, group_name FROM tg_mentions WHERE message_id IN ({q})", ids):
                groups.setdefault(r[0], []).append(r[1])
            for r in c.execute(f"SELECT message_id, kind, value FROM tg_iocs WHERE message_id IN ({q})", ids):
                iocs.setdefault(r[0], {}).setdefault(r[1], []).append(r[2])
    finally:
        c.close()
    for r in rows:
        gs = [r["canal_grupo"]] if r["canal_grupo"] else []
        for g in groups.get(r["id"], []):
            if g not in gs: gs.append(g)
        r["grupos"] = gs
        r["iocs"] = iocs.get(r["id"], {})
        r["tipo"] = r["tipo"] or "conversacion"
        try: r["pal"] = json.loads(r["palabras"] or "{}")
        except Exception: r["pal"] = {}
    return rows, total

def tg_feed_stats(f):
    return qcached("feed_stats", f, lambda: _tg_feed_stats_raw(f))

def _tg_feed_stats_raw(f):
    """Contadores y desgloses (como mostrar_stats de Andrómeda) para los filtros dados."""
    tg_ensure_class()
    where, args = _tg_where(f)
    c = db_connect()
    try:
        cuts = [_tg_cutoff(d) for d in (1, 7, 30, 60, 90)]
        row = c.execute("SELECT COUNT(*), " + ", ".join(["COALESCE(SUM(CASE WHEN m.posted_at >= ? THEN 1 ELSE 0 END),0)"] * 5)
                        + " " + _TG_FROM + where, cuts + args).fetchone()
        wd = _and(where, "m.posted_at IS NOT NULL")
        por_ano = [(r[0], r[1]) for r in c.execute("SELECT substr(m.posted_at,1,4), COUNT(*) " + _TG_FROM + wd + " GROUP BY 1 ORDER BY 1", args)]
        por_tipo = [(r[0], r[1]) for r in c.execute("SELECT COALESCE(k.tipo,'conversacion'), COUNT(*) " + _TG_FROM + where + " GROUP BY 1 ORDER BY 2 DESC", args)]
        por_canal = [(r[0], r[1]) for r in c.execute("SELECT m.channel, COUNT(*) " + _TG_FROM + where + " GROUP BY m.channel ORDER BY 2 DESC LIMIT 10", args)]
        por_dia = [(r[0], r[1]) for r in c.execute("SELECT substr(m.posted_at,1,10), COUNT(*) " + _TG_FROM + _and(wd, "m.posted_at >= ?") + " GROUP BY 1 ORDER BY 1", args + [cuts[4]])]
        heat = {}
        for r in c.execute("SELECT strftime('%w', m.posted_at), strftime('%H', m.posted_at), COUNT(*) " + _TG_FROM + wd + " GROUP BY 1, 2", args):
            if r[0] is not None and r[1] is not None: heat[(int(r[0]), int(r[1]))] = r[2]
        w2, a2 = _tg_where(f, include_group=False)
        por_grupo = [(r[0], r[1]) for r in c.execute(
            "SELECT gn, COUNT(*) FROM (SELECT m.id AS id, ch.group_name AS gn " + _TG_FROM + _and(w2, "ch.group_name IS NOT NULL")
            + " UNION SELECT m.id, tm.group_name " + _TG_FROM + "JOIN tg_mentions tm ON tm.message_id=m.id " + w2
            + ") GROUP BY gn ORDER BY 2 DESC LIMIT 12", a2 + a2)]
    finally:
        c.close()
    return {"total": row[0], "hoy": row[1], "ultimos7": row[2], "ultimos30": row[3], "ultimos60": row[4],
            "ultimos90": row[5], "por_ano": por_ano, "por_tipo": por_tipo, "por_canal": por_canal,
            "por_dia": por_dia, "heat": heat, "por_grupo": por_grupo}

def tg_event_dict(r):
    """Mensaje -> estructura de evento de Andrómeda (eventos.json), para enlazar ambas herramientas."""
    text = r.get("text") or ""
    pal = r.get("pal") or {}
    return {"id": r["id"], "fecha_deteccion": r.get("posted_at"), "fecha_noticia": r.get("posted_at"),
            "grupo": ", ".join(r["grupos"]) if r["grupos"] else "desconocido", "grupos_raw": r["grupos"],
            "tipo": r["tipo"], "descripcion": text[:500], "fuente": r.get("url"), "titulo": text[:120],
            "titulo_original": None, "amenaza_salud": bool(r["salud"]), "palabras_salud": pal.get("salud", []),
            "amenaza_energia": bool(r["energia"]), "palabras_energia": pal.get("energia", []),
            "views": r.get("views"), "forwards": None, "reactions": None,
            "meta": {"canal": r["channel"], "subscribers": r.get("subscribers"), "iocs": r.get("iocs", {})}}

# ---------------------------------------------------------------- traducción opcional (terminal)
_ES_WORDS = {"el", "la", "los", "las", "de", "del", "que", "y", "en", "un", "una", "por", "con", "para", "es", "se", "al", "su", "más"}

def _looks_spanish(text):
    w = re.findall(r"\w+", (text or "").lower())
    return len(w) >= 4 and sum(1 for x in w if x in _ES_WORDS) / len(w) > 0.18

def _tg_chunks(text, size=900):
    """Parte un texto en trozos <= size por frases/párrafos (las APIs de traducción rechazan textos largos)."""
    out, cur = [], ""
    for part in re.split(r"(?<=[.!?])\s+|\n+", text or ""):
        part = part.strip()
        if not part: continue
        while len(part) > size:
            if cur: out.append(cur); cur = ""
            out.append(part[:size]); part = part[size:]
        if cur and len(cur) + len(part) + 1 > size:
            out.append(cur); cur = ""
        cur = (cur + " " + part).strip() if cur else part
    if cur: out.append(cur)
    return out

def tg_translate(text, target="es"):
    """Traduce con Google Translate (opcional; envía el texto fuera). None si ya está en español, si está
    desactivado con OSINT_NO_EXTERNAL_TRANSLATE=1 o si falla. Los textos largos se traducen por trozos."""
    if os.environ.get("OSINT_NO_EXTERNAL_TRANSLATE") == "1": return None
    if not text or _looks_spanish(text): return None
    try:
        out = []
        for ch in _tg_chunks(text[:6000], 900):
            raw = http_get("https://translate.googleapis.com/translate_a/single",
                           params={"client": "gtx", "sl": "auto", "tl": target, "dt": "t", "q": ch}, timeout=15)
            data = json.loads(raw)
            out.append("".join(seg[0] for seg in data[0] if seg and seg[0]) or ch)
        res = "\n".join(out).strip()
        return res or None
    except Exception:
        return None

# ---------------------------------------------------------------- salida en terminal (estilo Andrómeda)
def _alert_style(r):
    tipo = r["tipo"]
    if r["salud"]: return "SALUD", C.RED, "🏥"
    if r["energia"]: return "ENERGÍA", C.RED, "⚡"
    if tipo in ("botnet", "ddos"): return tipo.upper(), C.MAG, "💀"
    if tipo == "ransomware": return "RANSOMWARE", C.RED, "🦠"
    if tipo == "conversacion": return "CONVERSACIÓN", C.D, "💬"
    return tipo.upper().replace("_", " "), C.YEL, "⚠"

def print_tg_alert(r, translate=False, full=False):
    fecha = (r["posted_at"] or "")[:19].replace("T", " ") or "??"
    label, col, icon = _alert_style(r)
    grupos = ", ".join(r["grupos"]) if r["grupos"] else "Desconocido"
    head = "MENSAJE" if r["tipo"] == "conversacion" else "ALERTA"
    extra = f" · {r['tipo']}" if label.lower().replace(" ", "_") != r["tipo"] and r["tipo"] != "conversacion" else ""
    print(f"\n{C.CYN}[{fecha}]{C.R} {col}{icon} {head} {label}{extra}{C.R} {C.GRN}{grupos}{C.R}")
    meta = f" {C.BLU}📢 Canal:{C.R} @{r['channel']}"
    if r.get("views"): meta += f"  ·  👁 {r['views']:,}"
    if r.get("fwd_from"): meta += f"  ·  ↪ reenviado de {r['fwd_from']}"
    print(meta)
    text = (r.get("text") or "").strip()
    if not full and len(text) > 900: text = text[:899] + "…"
    print(f" {C.GRN}📝 Contenido:{C.R}")
    for para in (text or "(sin texto: imagen, vídeo o archivo)").split("\n"):
        for ln in (textwrap.wrap(para, 100) or [""]):
            print("    " + ln)
    if translate:
        tr = tg_translate(r.get("text") or "")
        if tr:
            print(f" {C.GRN}🌐 Traducido:{C.R}")
            for ln in textwrap.wrap(tr, 100): print("    " + ln)
    io_ = r.get("iocs") or {}
    bits = []
    if io_.get("ip"): bits.append("IPs: " + ", ".join(defang(x) for x in io_["ip"][:6]))
    if io_.get("domain"): bits.append("dominios: " + ", ".join(defang(x) for x in io_["domain"][:6]))
    if io_.get("cve"): bits.append("CVE: " + ", ".join(io_["cve"][:4]))
    if io_.get("hashtag"): bits.append("#" + " #".join(io_["hashtag"][:6]))
    if bits: print(f" {C.MAG}🧩 IOCs:{C.R} " + "  |  ".join(bits))
    pal = (r.get("pal") or {}).get("salud", []) + (r.get("pal") or {}).get("energia", [])
    if pal: print(f" {C.RED}⚑ Palabras clave:{C.R} " + ", ".join(pal[:6]))
    if r.get("url"): print(f" {C.YEL}🔗 Enlace:{C.R} {r['url']}")

def print_tg_table(rows):
    if not rows:
        cprint("\n  Sin mensajes.", color=C.YEL); return
    print(f"\n{C.B}{C.RED}🚨 MENSAJES ({len(rows)}){C.R}")
    print(f"{'Fecha':12} {'Grupo':14} {'Tipo':13} {'Salud'} {'Energía'} {'Canal':16} Descripción")
    print("-" * 110)
    for r in rows:
        grupo = (r["grupos"][0] if r["grupos"] else "desconocido")[:14]
        desc = " ".join((r.get("text") or "").split())[:50]
        if len(r.get("text") or "") > 50: desc += "..."
        print(f"{(r['posted_at'] or '??')[:10]:12} {C.GRN}{grupo:14}{C.R} {C.RED}{r['tipo'][:13]:13}{C.R} "
              f"{'🏥' if r['salud'] else '':5} {'⚡' if r['energia'] else '':5} @{r['channel'][:15]:16} {desc}")

def print_tg_stats(f):
    s = tg_feed_stats(f)
    if not s["total"]:
        cprint("\n  No hay mensajes con esos filtros.", color=C.YEL); return
    tot = s["total"]
    bar = lambda n: "█" * int((n / tot * 100) // 5) + "░" * (20 - int((n / tot * 100) // 5))
    print(f"\n{C.B}{C.CYN}📊 ESTADÍSTICAS · mensajes de Telegram{C.R}")
    print(f"{C.GRN}Total: {tot}{C.R}")
    print(f"Hoy: {s['hoy']} | 7d: {s['ultimos7']} | 30d: {s['ultimos30']} | 60d: {s['ultimos60']} | 90d: {s['ultimos90']}\n")
    print(f"{C.YEL}Por año:{C.R}")
    for a, n in s["por_ano"]: print(f" {a}: {n}")
    print(f"\n{C.YEL}Por grupo:{C.R}")
    for g, n in s["por_grupo"][:10]: print(f" {g[:20]:20} {n:5} ({n / tot * 100:5.1f}%) {C.CYN}{bar(n)}{C.R}")
    print(f"\n{C.MAG}Por tipo:{C.R}")
    for t, n in s["por_tipo"]: print(f" {t:24} {n:5} ({n / tot * 100:5.1f}%) {C.BLU}{bar(n)}{C.R}")
    print(f"\n{C.YEL}Por canal:{C.R}")
    for ch, n in s["por_canal"]: print(f" @{ch[:22]:22} {n:5} ({n / tot * 100:5.1f}%) {C.CYN}{bar(n)}{C.R}")

def menu_feed():
    banner(); hr("═"); cprint("  MENSAJES · estilo Andrómeda", color=C.CYN, bold=True); hr("═")
    f = {"grupo": input_prompt("  Grupo (Enter = todos) > "),
         "canal": input_prompt("  Canal (Enter = todos) > ").lstrip("@")}
    t = input_prompt("  Tipo: ddos/botnet/ransomware/malware/phishing/exploit/filtración/… (Enter = todos) > ").lower()
    f["tipo"] = t if t in MSG_TIPOS else ""
    f["q"] = input_prompt("  Texto a buscar (Enter = ninguno) > ")
    d = input_prompt("  Últimos N días (Enter = todos) > ")
    f["days"] = int(d) if d.isdigit() and int(d) > 0 else None
    f["salud"] = input_prompt("  Solo amenazas de SALUD 🏥 ? [s/N] > ").lower() == "s"
    f["energia"] = input_prompt("  Solo amenazas de ENERGÍA ⚡ ? [s/N] > ").lower() == "s"
    translate = input_prompt("  Traducir al español? (envía el texto a Google Translate) [s/N] > ").lower() == "s"
    off, page = 0, 12
    while True:
        rows, total = tg_feed_query(f, page, off)
        if not rows and off == 0:
            cprint("\n  Sin mensajes con esos filtros. ¿Ya ejecutaste la descarga (menú t → 1)?", color=C.YEL); break
        for r in rows: print_tg_alert(r, translate=translate)
        off += len(rows)
        cprint(f"\n  Mostrando {min(off, total)} de {total}", color=C.D)
        if off >= total: break
        s = input_prompt("  Enter = más · t = tabla de estos · e = estadísticas · q = salir > ").lower()
        if s == "q": break
        if s == "t": print_tg_table(rows)
        elif s == "e": print_tg_stats(f)
    input_prompt("  Enter…")

# ---------------------------------------------------------------- IOCs y C2
_IOC_KINDS = ("ip", "domain", "url", "md5", "sha1", "sha256", "email", "cve")
_C2_RX = re.compile(r"(?<!\w)c2(?!\w)|c&c|command[- ]and[- ]control|cobalt ?strike|(?<!\w)beacon(?!\w)|(?<!\w)stager(?!\w)|"
                    r"(?<!\w)loader(?!\w)|(?<!\w)payload(?!\w)|(?<!\w)botnet(?!\w)|(?<!\w)mirai(?!\w)|(?<!\w)backdoor(?!\w)|"
                    r"reverse shell|(?<!\w)implant(?!\w)|командн\w+ сервер|управляющ\w+ сервер", re.I)
_IOC_DONE = [False]

def tg_c2_context(text):
    """(1, palabra) si el mensaje habla de C2 / infraestructura de control; si no (0, None)."""
    m = _C2_RX.search(text or "")
    return (1, m.group(0).lower()[:40]) if m else (0, None)

def _ioc_group_cols(chg, ments, channel, mid):
    gk, gn = chg.get(channel, (None, None))
    keys = [gk] if gk else []; names = [gn] if gn else []
    for k, n in ments.get(mid, []):
        if k not in keys: keys.append(k); names.append(n)
    return "; ".join(names), (("|" + "|".join(keys) + "|") if keys else "")

def tg_ensure_iocs():
    """Una sola vez: (1) copia a cada IOC su propio contexto (canal, fecha, enlace, grupos) para que sea independiente
    de los mensajes; (2) extrae los tipos nuevos (url/hash/email) y marca C2 en mensajes de versiones anteriores."""
    if _IOC_DONE[0]: return
    c = db_connect()
    try:
        flags = {r[0] for r in c.execute("SELECT k FROM meta WHERE k IN ('tg_ioc_den','tg_ioc_v2')")}
        if "tg_ioc_den" in flags and "tg_ioc_v2" in flags:
            _IOC_DONE[0] = True; return
        chg = {r[0]: (r[1], r[2]) for r in c.execute("SELECT username, group_key, group_name FROM tg_channels")}
        ments = {}
        for r in c.execute("SELECT message_id, group_key, group_name FROM tg_mentions"):
            ments.setdefault(r[0], []).append((r[1], r[2]))
        if "tg_ioc_den" not in flags:
            c.execute("UPDATE tg_iocs SET channel=(SELECT channel FROM tg_messages WHERE id=tg_iocs.message_id), "
                      "posted_at=(SELECT posted_at FROM tg_messages WHERE id=tg_iocs.message_id), "
                      "msg_url=(SELECT url FROM tg_messages WHERE id=tg_iocs.message_id), "
                      "msg_ref=(SELECT msg_id FROM tg_messages WHERE id=tg_iocs.message_id) WHERE channel IS NULL")
            for r in c.execute("SELECT DISTINCT message_id, channel FROM tg_iocs WHERE gkeys IS NULL").fetchall():
                gns, gks = _ioc_group_cols(chg, ments, r[1], r[0])
                c.execute("UPDATE tg_iocs SET groups=?, gkeys=? WHERE message_id=?", (gns, gks, r[0]))
            c.execute("INSERT OR REPLACE INTO meta(k, v) VALUES ('tg_ioc_den', ?)", (now_iso(),))
            c.commit()
            try:
                c.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_tg_iocs_ref ON tg_iocs(channel, msg_ref, kind, value)")
                c.commit()
            except Exception:
                pass
        if "tg_ioc_v2" not in flags:
            rd = db_connect()
            try:
                cur = rd.execute("SELECT id, text, channel, posted_at, url, msg_id FROM tg_messages")
                while True:
                    chunk = cur.fetchmany(4000)
                    if not chunk: break
                    for r in chunk:
                        text = r["text"] or ""
                        c2f, ctx = tg_c2_context(text)
                        if c2f:
                            c.execute("UPDATE tg_iocs SET c2=1, ctx=? WHERE message_id=? AND kind IN ('ip','domain')", (ctx, r["id"]))
                        gns, gks = _ioc_group_cols(chg, ments, r["channel"], r["id"])
                        for kind, vals in tg_extract(text).items():
                            if kind not in ("url", "md5", "sha1", "sha256", "email"): continue
                            for v in vals:
                                c.execute("INSERT OR IGNORE INTO tg_iocs(message_id, kind, value, c2, ctx, channel, posted_at, msg_url, "
                                          "msg_ref, groups, gkeys) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                                          (r["id"], kind, v, c2f if kind == "url" else 0, ctx if kind == "url" else None,
                                           r["channel"], r["posted_at"], r["url"], r["msg_id"], gns, gks))
                    c.commit()
            finally:
                rd.close()
            c.execute("INSERT OR REPLACE INTO meta(k, v) VALUES ('tg_ioc_v2', ?)", (now_iso(),))
            c.commit()
        _IOC_DONE[0] = True
    finally:
        c.close()

_ANDRO_IP_CACHE = {"sig": None, "ips": set()}

def andromeda_ip_set():
    """IPs presentes en los JSON de Andrómeda (solo lectura; con caché por fecha/tamaño)."""
    sig = []
    for fn in _ANDRO_FILES:
        p = os.path.join(ANDROMEDA_DIR, fn)
        if os.path.isfile(p): sig.append((fn, int(os.path.getmtime(p)), os.path.getsize(p)))
    if sig == _ANDRO_IP_CACHE["sig"]: return _ANDRO_IP_CACHE["ips"]
    ips = set()
    for fn, _m, size in sig:
        if size > 300 * 1024 * 1024: continue
        try:
            with open(os.path.join(ANDROMEDA_DIR, fn), "r", encoding="utf-8", errors="replace") as f:
                ips.update(_RX_IP4.findall(f.read()))
        except Exception:
            pass
    _ANDRO_IP_CACHE["sig"] = sig; _ANDRO_IP_CACHE["ips"] = ips
    return ips

def tg_ioc_rep(c, kind, value):
    """Reputación local: ¿aparece en Feodo / URLhaus / otras fuentes de tu base, o en Andrómeda?"""
    out = []
    if kind in ("ip", "domain", "url"):
        like = "%" + value + "%"
        for r in c.execute("SELECT DISTINCT source FROM evidence WHERE source IN "
                           "('cyber_feodo','cyber_urlhaus','cyber_ransomware','cyber_ransomlook','cyber_cisa') "
                           "AND (url LIKE ? OR snippet LIKE ? OR title LIKE ?) LIMIT 6", (like, like, like)):
            out.append({"cyber_feodo": "Feodo C2", "cyber_urlhaus": "URLhaus", "cyber_ransomware": "Ransomware.live",
                        "cyber_ransomlook": "RansomLook", "cyber_cisa": "CISA KEV"}.get(r[0], r[0]))
    if kind == "ip" and value in andromeda_ip_set(): out.append("Andrómeda")
    return out

def _ioc_where(f, ioc):
    w = ["i.kind IN (" + ",".join("?" * len(_IOC_KINDS)) + ")"]; a = list(_IOC_KINDS)
    t = ioc.get("tipo")
    if t == "hash": w.append("i.kind IN ('md5','sha1','sha256')")
    elif t in _IOC_KINDS: w.append("i.kind=?"); a.append(t)
    if ioc.get("c2"): w.append("i.c2=1")
    if ioc.get("q"): w.append("i.value LIKE ?"); a.append("%" + ioc["q"].lower() + "%")
    g = (f.get("grupo") or "").strip()
    if g:
        key, display = tg_resolve_group(g)
        cond = "i.gkeys LIKE ?"; args = ["%|" + key + "|%"]
        if key not in _GI["display"] and len(display.strip()) >= 4:
            cond += " OR i.groups LIKE ?"; args.append("%" + display.strip() + "%")
        w.append("(" + cond + ")"); a += args
    return " WHERE " + " AND ".join(w), a

def tg_ioc_query(f, ioc, limit=50, offset=0, with_rep=True):
    return qcached("ioc_query", [f, ioc, limit, offset, with_rep], lambda: _tg_ioc_query_raw(f, ioc, limit, offset, with_rep))

def _tg_ioc_query_raw(f, ioc, limit=50, offset=0, with_rep=True):
    """IOCs agrupados por valor, con grupos, canales, fechas, C2 y reputación local. -> (filas, total)."""
    tg_ensure_iocs()
    where, a = _ioc_where(f, ioc)
    c = db_connect()
    try:
        total = c.execute("SELECT COUNT(*) FROM (SELECT 1 FROM tg_iocs i" + where + " GROUP BY i.kind, i.value)", a).fetchone()[0]
        rows = [dict(r) for r in c.execute(
            "SELECT i.kind AS kind, i.value AS value, COUNT(*) AS n, SUM(i.c2) AS c2n, MAX(i.ctx) AS ctx, "
            "MIN(i.posted_at) AS first, MAX(i.posted_at) AS last, COUNT(DISTINCT i.channel) AS nch FROM tg_iocs i"
            + where + " GROUP BY i.kind, i.value ORDER BY c2n DESC, n DESC, last DESC LIMIT ? OFFSET ?",
            a + [int(limit), int(offset)])]
        for r in rows:
            gc = Counter()
            for gs, n in c.execute("SELECT i.groups, COUNT(*) FROM tg_iocs i WHERE i.kind=? AND i.value=? GROUP BY i.groups",
                                   (r["kind"], r["value"])):
                for g_ in (gs or "").split("; "):
                    if g_: gc[g_] += n
            r["grupos"] = gc.most_common(3)
            r["canales"] = [(x[0], x[1]) for x in c.execute(
                "SELECT i.channel, COUNT(*) FROM tg_iocs i WHERE i.kind=? AND i.value=? AND i.channel IS NOT NULL "
                "GROUP BY i.channel ORDER BY 2 DESC LIMIT 3", (r["kind"], r["value"]))]
            u = c.execute("SELECT i.msg_url FROM tg_iocs i WHERE i.kind=? AND i.value=? ORDER BY i.posted_at DESC LIMIT 1",
                          (r["kind"], r["value"])).fetchone()
            r["url"] = u[0] if u else None
            r["c2"] = bool(r["c2n"])
            r["rep"] = tg_ioc_rep(c, r["kind"], r["value"]) if with_rep else []
    finally:
        c.close()
    return rows, total

def tg_ioc_stats(f):
    return qcached("ioc_stats", f, lambda: _tg_ioc_stats_raw(f))

def _tg_ioc_stats_raw(f):
    tg_ensure_iocs()
    where, a = _ioc_where(f, {})
    c = db_connect()
    try:
        por_tipo = [(r[0], r[1]) for r in c.execute("SELECT i.kind, COUNT(DISTINCT i.value) FROM tg_iocs i" + where +
                                                    " GROUP BY i.kind ORDER BY 2 DESC", a)]
        c2_total = c.execute("SELECT COUNT(*) FROM (SELECT 1 FROM tg_iocs i" + where +
                             " AND i.c2=1 AND i.kind IN ('ip','domain','url') GROUP BY i.kind, i.value)", a).fetchone()[0]
        top = [(r[0], r[1], r[2]) for r in c.execute("SELECT i.kind, i.value, COUNT(*) n FROM tg_iocs i" + where +
                                                     " AND i.kind IN ('ip','domain') GROUP BY i.kind, i.value ORDER BY n DESC LIMIT 10", a)]
        per_group = {}
        for gs, k, v in c.execute("SELECT DISTINCT i.groups, i.kind, i.value FROM tg_iocs i" + where +
                                  " AND i.c2=1 AND i.kind IN ('ip','domain','url') LIMIT 200000", a):
            for g_ in ((gs or "").split("; ") if gs else ["—"]):
                per_group.setdefault(g_ or "—", set()).add(k + ":" + v)
        c2_grupo = sorted(((g_, len(s)) for g_, s in per_group.items()), key=lambda x: -x[1])[:10]
        por_mes = [(r[0], r[1]) for r in c.execute("SELECT substr(fst,1,7) mth, COUNT(*) FROM (SELECT MIN(i.posted_at) fst FROM tg_iocs i" +
                                                   where + " GROUP BY i.kind, i.value) WHERE fst IS NOT NULL GROUP BY mth ORDER BY mth", a)]
    finally:
        c.close()
    return {"por_tipo": por_tipo, "c2_total": c2_total, "top": top, "c2_grupo": c2_grupo, "por_mes": por_mes}

def ioc_filters_from_qs(qs):
    g = lambda k: (qs.get(k, [""])[0] or "").strip()
    t = g("ioc_tipo").lower()
    return {"tipo": t if t in _IOC_KINDS or t == "hash" else "", "c2": g("c2") == "1", "q": g("ioc_q")}

def _ioc_qs(ioc, page=None):
    d = {}
    if ioc.get("tipo"): d["ioc_tipo"] = ioc["tipo"]
    if ioc.get("c2"): d["c2"] = "1"
    if ioc.get("q"): d["ioc_q"] = ioc["q"]
    if page and page > 1: d["ioc_page"] = str(page)
    return d

def _defang_ioc(kind, v):
    if kind == "url": return v.replace("http", "hxxp", 1).replace(".", "[.]")
    if kind == "email": return v.replace("@", "[@]").replace(".", "[.]")
    if kind in ("ip", "domain"): return v.replace(".", "[.]")
    return v

def ioc_export_rows(f, ioc, limit=100000):
    rows, _t = tg_ioc_query(f, ioc, limit, 0, with_rep=False)
    return rows

def api_iocs(qs):
    f = feed_filters_from_qs(qs); ioc = ioc_filters_from_qs(qs)
    data = [{"tipo": r["kind"], "valor": r["value"], "c2": r["c2"], "contexto_c2": r["ctx"] if r["c2"] else None,
             "menciones": r["n"], "primera": r["first"], "ultima": r["last"], "grupos": [g for g, _ in r["grupos"]],
             "canales": [c for c, _ in r["canales"]], "mensaje": r["url"]} for r in ioc_export_rows(f, ioc)]
    return "application/json; charset=utf-8", json.dumps({"total": len(data), "iocs": data}, ensure_ascii=False).encode("utf-8")

def _csv_row(w, row):
    """Escribe una fila CSV neutralizando fórmulas (=, +, -, @) para que no se ejecuten al abrirla en Excel/LibreOffice."""
    w.writerow([("'" + x) if isinstance(x, str) and x[:1] in ("=", "+", "-", "@", "\t", "\r") else x for x in row])

def csv_iocs(qs):
    f = feed_filters_from_qs(qs); ioc = ioc_filters_from_qs(qs)
    buf = io.StringIO(); w = csv.writer(buf)
    w.writerow(["tipo", "valor", "c2", "contexto_c2", "menciones", "primera", "ultima", "grupos", "canales", "mensaje"])
    for r in ioc_export_rows(f, ioc):
        _csv_row(w, [r["kind"], r["value"], int(r["c2"]), r["ctx"] if r["c2"] else "", r["n"], r["first"] or "", r["last"] or "",
                    "; ".join(g for g, _ in r["grupos"]), "; ".join(c for c, _ in r["canales"]), r["url"] or ""])
    return "text/csv; charset=utf-8", buf.getvalue().encode("utf-8-sig")

def txt_iocs(qs):
    """Lista simple (un IOC por línea, valor real) para pegar en un bloqueador/SIEM."""
    f = feed_filters_from_qs(qs); ioc = ioc_filters_from_qs(qs)
    return "text/plain; charset=utf-8", ("\n".join(r["value"] for r in ioc_export_rows(f, ioc)) + "\n").encode("utf-8")

def print_iocs(f, ioc, limit=30):
    rows, total = tg_ioc_query(f, ioc, limit, 0)
    if not rows:
        cprint("\n  Sin IOCs con esos filtros (¿ya escaneaste los canales?).", color=C.YEL); return
    print(f"\n{C.B}{C.CYN}🧬 IOCs y C2{C.R}  ({total} únicos)")
    print(f"{'Tipo':7} {'C2':3} {'Men.':5} {'Grupo':16} IOC")
    print("-" * 100)
    for r in rows:
        g = (r["grupos"][0][0] if r["grupos"] else "—")[:16]
        c2 = (C.RED + "C2" + C.R) if r["c2"] else "  "
        rep_ = ("  [" + ", ".join(r["rep"]) + "]") if r["rep"] else ""
        print(f"{r['kind']:7} {c2:3} {r['n']:5} {C.GRN}{g:16}{C.R} {_defang_ioc(r['kind'], r['value'])[:70]}{rep_}")

# ---------------------------------------------------------------- limpiar datos por panel (sin afectar a los demás)
_CLEAR_TG = ("tg_escaner", "tg_mensajes", "tg_iocs", "tg_grupos", "tg_canales")
_CLEAR_ALL = _CLEAR_TG + ("msg_item", "ioc_item", "base_modo", "historial_modo", "historial_item", "entidad")
_FLASH = {"msg": ""}

def _take_flash():
    m = _FLASH.get("msg") or ""
    _FLASH["msg"] = ""
    return ('<div class="notice dict">ℹ️ ' + html.escape(m) + '</div>') if m else ""

def db_clear(scope, form):
    """Borra los datos de UN panel sin tocar los demás. form: dict de listas (como parse_qs). -> (filas, texto)."""
    g = lambda k: (form.get(k, [""])[0] or "").strip()
    if scope not in _CLEAR_ALL: return 0, "Acción no válida."
    if scope in _CLEAR_TG and tg_job_state()["running"]:
        return 0, "No se puede limpiar mientras el escáner está en marcha: páralo primero."
    if scope == "historial_item":
        sid = g("id")
        if not sid.isdigit(): return 0, "ID de búsqueda no válido."
        history_delete(search_id=int(sid))
        return 1, "Búsqueda #" + sid + " borrada del historial."
    if scope == "historial_modo":
        m = g("mode")
        if m not in (MODE_CRIME, MODE_CYBER): return 0, "Modo no válido."
        n = history_delete(mode=m)
        return n, "Historial de búsquedas de " + m + " borrado (" + str(n) + " búsquedas). Entidades y evidencias intactas."
    c = db_connect(); n = 0; txt = ""
    try:
        if scope == "tg_escaner":
            n = c.execute("SELECT COUNT(*) FROM tg_scans").fetchone()[0]
            c.execute("DELETE FROM tg_scans")
            c.execute("UPDATE tg_channels SET last_checked=NULL, last_post_id=0, last_error=NULL, via=NULL, status='pendiente'")
            txt = ("Escáner limpiado: historial de escaneos y estado de cada canal. Mensajes, IOCs, canales y grupos se conservan; "
                   "el próximo escaneo leerá los canales desde el principio.")
        elif scope == "tg_mensajes":
            n = c.execute("SELECT COUNT(*) FROM tg_messages").fetchone()[0]
            for t in ("tg_msg_class", "tg_mentions", "tg_messages"): c.execute("DELETE FROM " + t)
            c.execute("UPDATE tg_channels SET n_messages=0, first_post_at=NULL, last_post_at=NULL, last_post_id=0, last_checked=NULL, "
                      "status=CASE WHEN status IN ('ok','vacio') THEN 'pendiente' ELSE status END")
            txt = ("Mensajes borrados (" + format(n, ",") + ") con su clasificación y menciones. IOCs, canales y escaneos se conservan; "
                   "el próximo escaneo vuelve a leer los canales.")
        elif scope == "tg_iocs":
            n = c.execute("SELECT COUNT(*) FROM tg_iocs").fetchone()[0]
            c.execute("DELETE FROM tg_iocs")
            txt = "IOCs y C2 borrados (" + format(n, ",") + " registros). Mensajes y canales se conservan."
        elif scope == "tg_grupos":
            n = c.execute("SELECT COUNT(*) FROM tg_mentions").fetchone()[0]
            for t in ("tg_mentions", "tg_probes", "tg_discovered"): c.execute("DELETE FROM " + t)
            txt = "Grupos limpiados: menciones, canales descubiertos y búsquedas pasivas. Mensajes, canales e IOCs se conservan."
        elif scope == "tg_canales":
            n = c.execute("SELECT COUNT(*) FROM tg_channels").fetchone()[0]
            for t in ("tg_channels", "tg_channel_titles", "tg_channel_events"): c.execute("DELETE FROM " + t)
            txt = ("Canales borrados (" + str(n) + ") con sus metadatos y eventos. Mensajes e IOCs se conservan; "
                   "se vuelven a cargar desde tg_channels.txt en el próximo escaneo.")
        elif scope == "msg_item":
            mid = g("id")
            if not mid.isdigit(): return 0, "ID de mensaje no válido."
            row = c.execute("SELECT channel FROM tg_messages WHERE id=?", (int(mid),)).fetchone()
            for t in ("tg_msg_class", "tg_mentions"): c.execute("DELETE FROM " + t + " WHERE message_id=?", (int(mid),))
            n = c.execute("DELETE FROM tg_messages WHERE id=?", (int(mid),)).rowcount
            if row: c.execute("UPDATE tg_channels SET n_messages=(SELECT COUNT(*) FROM tg_messages WHERE channel=?) WHERE username=?", (row[0], row[0]))
            txt = "Mensaje borrado. Sus IOCs se conservan en la sección IOCs."
        elif scope == "ioc_item":
            kind, val = g("kind"), g("value")
            if kind not in _IOC_KINDS or not val: return 0, "IOC no válido."
            n = c.execute("DELETE FROM tg_iocs WHERE kind=? AND value=?", (kind, val)).rowcount
            txt = "IOC borrado (" + str(n) + " citas)."
        elif scope == "base_modo":
            m = g("mode")
            if m not in (MODE_CRIME, MODE_CYBER): return 0, "Modo no válido."
            n = c.execute("SELECT COUNT(*) FROM entities WHERE category=?", (m,)).fetchone()[0]
            c.execute("DELETE FROM sanctions WHERE entity_id IN (SELECT id FROM entities WHERE category=?)", (m,))
            c.execute("DELETE FROM aliases WHERE entity_id IN (SELECT id FROM entities WHERE category=?)", (m,))
            c.execute("DELETE FROM evidence WHERE category=? OR entity_id IN (SELECT id FROM entities WHERE category=?)", (m, m))
            c.execute("DELETE FROM search_hits WHERE search_id IN (SELECT id FROM searches WHERE category=?)", (m,))
            c.execute("DELETE FROM searches WHERE category=?", (m,))
            c.execute("DELETE FROM entities WHERE category=?", (m,))
            txt = "Base del modo " + m + " borrada (" + str(n) + " entidades, con sus evidencias, señalamientos, alias e historial). Telegram no se toca."
        elif scope == "entidad":
            eid = g("id")
            if not eid.isdigit(): return 0, "ID de entidad no válido."
            for t in ("sanctions", "aliases", "evidence"): c.execute("DELETE FROM " + t + " WHERE entity_id=?", (int(eid),))
            n = c.execute("DELETE FROM entities WHERE id=?", (int(eid),)).rowcount
            txt = "Entidad #" + eid + " borrada con sus evidencias."
        c.commit()
    finally:
        c.close()
    _BASE_CACHE["v"] = None; _NAMES_CACHE["v"] = None
    return n, txt

def _clear_form(scope, label, confirm_text, back="/telegram", mini=False, **fields):
    """Botón 🗑 de un panel: POST /limpiar con token y confirmación. Solo borra lo de ese panel."""
    d = dict(fields); d.update({"tok": PANEL_TOKEN, "scope": scope, "back": back})
    js = "return confirm(" + json.dumps(confirm_text, ensure_ascii=False) + ")"
    return ('<form method="post" action="/limpiar" class="clear-form" onsubmit="' + html.escape(js, quote=True) + '">' +
            _hidden_inputs(d) + '<button class="' + ("clear-mini" if mini else "clear-btn") + '" title="' +
            html.escape(confirm_text.split("\n")[0], quote=True) + '">' + html.escape(label) + '</button></form>')

def tg_group_history(name):
    key, display = tg_resolve_group(name)
    known_group = key in _GI["display"]
    where = "ch.group_key=? OR g.group_key=?"
    a = (key, key)
    if not known_group and len(display.strip()) >= 4:        # grupo fuera del diccionario: busca también por texto
        where += " OR m.text LIKE ?"
        a = (key, key, f"%{display.strip()}%")
    cte = ("WITH ids(id) AS (SELECT DISTINCT m.id FROM tg_messages m "
           "LEFT JOIN tg_channels ch ON ch.username=m.channel "
           "LEFT JOIN tg_mentions g ON g.message_id=m.id WHERE " + where + ") ")
    c = db_connect()
    try:
        chans = [dict(r) for r in c.execute(
            "SELECT username,title,description,subscribers,status,last_checked,n_messages,channel_id,created_at,"
            "first_post_at,last_post_at,counters,verified,photo_url,via,handle,origen FROM tg_channels "
            "WHERE group_key=? ORDER BY n_messages DESC", (key,))]
        titles = [dict(r) for r in c.execute(
            "SELECT t.username,t.title,t.seen_at FROM tg_channel_titles t JOIN tg_channels ch "
            "ON ch.username=t.username WHERE ch.group_key=? ORDER BY t.seen_at", (key,))]
        n_own = c.execute("SELECT COUNT(*) FROM tg_messages m JOIN tg_channels ch ON ch.username=m.channel "
                          "WHERE ch.group_key=?", (key,)).fetchone()[0]
        total, first, last = c.execute(cte + "SELECT COUNT(*), MIN(posted_at), MAX(posted_at) FROM tg_messages "
                                       "WHERE id IN (SELECT id FROM ids)", a).fetchone()
        monthly = [(r[0], r[1]) for r in c.execute(cte + "SELECT substr(posted_at,1,7) mth, COUNT(*) FROM tg_messages "
                   "WHERE id IN (SELECT id FROM ids) AND posted_at IS NOT NULL GROUP BY mth ORDER BY mth", a)]
        daily = [(r[0], r[1]) for r in c.execute(cte + "SELECT substr(posted_at,1,10) d, COUNT(*) FROM tg_messages "
                 "WHERE id IN (SELECT id FROM ids) AND posted_at IS NOT NULL GROUP BY d ORDER BY d", a)]
        heat = {}
        for r in c.execute(cte + "SELECT strftime('%w', posted_at), strftime('%H', posted_at), COUNT(*) FROM tg_messages "
                           "WHERE id IN (SELECT id FROM ids) AND posted_at IS NOT NULL GROUP BY 1, 2", a):
            if r[0] is not None and r[1] is not None: heat[(int(r[0]), int(r[1]))] = r[2]
        by_channel = [(r[0], r[1]) for r in c.execute(cte + "SELECT channel, COUNT(*) n FROM tg_messages "
                      "WHERE id IN (SELECT id FROM ids) GROUP BY channel ORDER BY n DESC LIMIT 12", a)]
        iocs = {}
        for kind, val, n in c.execute(cte + "SELECT kind, value, COUNT(*) n FROM tg_iocs WHERE message_id IN "
                                      "(SELECT id FROM ids) GROUP BY kind, value ORDER BY n DESC LIMIT 800", a):
            iocs.setdefault(kind, [])
            if len(iocs[kind]) < 12: iocs[kind].append((val, n))
        comen = [(r[0], r[1], r[2]) for r in c.execute(
            cte + "SELECT group_key, MAX(group_name), COUNT(*) n FROM tg_mentions WHERE message_id IN "
            "(SELECT id FROM ids) AND group_key != ? GROUP BY group_key ORDER BY n DESC LIMIT 15", a + (key,))]
        recent = [dict(r) for r in c.execute(cte + "SELECT channel,msg_id,posted_at,text,url FROM tg_messages "
                  "WHERE id IN (SELECT id FROM ids) ORDER BY posted_at DESC LIMIT 15", a)]
        oldest = [dict(r) for r in c.execute(cte + "SELECT channel,msg_id,posted_at,text,url FROM tg_messages "
                  "WHERE id IN (SELECT id FROM ids) AND posted_at IS NOT NULL ORDER BY posted_at ASC LIMIT 5", a)]
        sqk = norm_name(display).replace(" ", "")
        discovered = []
        if len(sqk) >= 5:
            discovered = [(r[0], r[1], r[2]) for r in c.execute(
                "SELECT username, n_refs, found_in FROM tg_discovered WHERE REPLACE(username,'_','') LIKE ? "
                "ORDER BY n_refs DESC LIMIT 15", (f"%{sqk}%",))]
        probe = c.execute("SELECT probed_at, n_probed, n_found FROM tg_probes WHERE group_key=? ORDER BY id DESC LIMIT 1",
                          (key,)).fetchone()
        ent = c.execute("SELECT id,name,type,category FROM entities WHERE name_norm=? ORDER BY id LIMIT 1",
                        (norm_name(display),)).fetchone()
        events, other = [], []
        for ev in c.execute("SELECT e.username, e.kind, e.text, e.at FROM tg_channel_events e JOIN tg_channels ch "
                            "ON ch.username=e.username WHERE ch.group_key=? ORDER BY e.at", (key,)):
            events.append(((ev["at"] or ""), f"@{ev['username']}: {ev['text'] or ev['kind']}"))
        if ent:
            for s in c.execute("SELECT list_name, program, listed_date FROM sanctions WHERE entity_id=?", (ent["id"],)):
                events.append((s["listed_date"] or "", f"Señalamiento: {s['list_name']} — {s['program'] or ''}"))
            for ev in c.execute("SELECT source, MIN(seen_at) s, COUNT(*) n FROM evidence WHERE entity_id=? GROUP BY source",
                                (ent["id"],)):
                other.append({"source": ev["source"], "first": ev["s"], "n": ev["n"]})
    finally:
        c.close()
    peaks = []
    if len(daily) >= 5:
        vals = [n for _, n in daily]
        mean = statistics.mean(vals); sd = statistics.pstdev(vals)
        peaks = [(d, n) for d, n in daily if n >= max(5, mean + 2 * sd)]
        peaks.sort(key=lambda x: -x[1]); peaks = peaks[:8]
    if first: events.append((first, f"Primer mensaje en Telegram ({(oldest[0]['channel'] if oldest else '?')})"))
    for d, n in peaks: events.append((d, f"Pico de actividad: {n} mensajes"))
    for t in titles[1:]: events.append(((t["seen_at"] or "")[:10], f"Canal @{t['username']} con nuevo nombre: {t['title']}"))
    events.sort(key=lambda x: x[0] or "")
    return {"key": key, "display": display, "known": known_group, "channels": chans, "titles": titles,
            "members": list(_GI["members"].get(key, [])),
            "n_own": n_own, "total": total or 0, "first": first, "last": last, "monthly": monthly,
            "daily": daily, "heat": heat, "by_channel": by_channel, "peaks": peaks, "iocs": iocs,
            "comentions": comen, "recent": recent, "oldest": oldest, "events": events,
            "other_sources": other, "entity": dict(ent) if ent else None, "discovered": discovered,
            "probe": dict(probe) if probe else None, "andromeda": andromeda_group_data(display, key)}

def tg_groups_overview(limit=200):
    """Lista de grupos con actividad: key -> {display, canales, propios, menciones}."""
    c = db_connect(); res = {}
    try:
        for r in c.execute("SELECT group_key, MAX(group_name) gn, COUNT(*) nc, SUM(n_messages) nm FROM tg_channels "
                           "WHERE group_key IS NOT NULL GROUP BY group_key"):
            res[r["group_key"]] = {"display": r["gn"] or r["group_key"], "canales": r["nc"], "propios": r["nm"] or 0, "menciones": 0}
        for r in c.execute("SELECT group_key, MAX(group_name) gn, COUNT(*) n FROM tg_mentions GROUP BY group_key"):
            d = res.setdefault(r["group_key"], {"display": r["gn"] or r["group_key"], "canales": 0, "propios": 0, "menciones": 0})
            d["menciones"] = r["n"]
    finally:
        c.close()
    items = sorted(res.items(), key=lambda kv: -(kv[1]["propios"] + kv[1]["menciones"]))
    return items[:limit]

# ---------------------------------------------------------------- salida en terminal
def _bar(n, mx, width=30):
    return "█" * max(1 if n else 0, int(width * n / mx)) if mx else ""

def _print_discover_summary(s):
    if s.get("omitido"):
        cprint("  Ya se buscó este grupo en las últimas 24 h (usa --tg-discover NOMBRE para repetirlo).", color=C.D)
        return
    cprint(f"  Búsqueda pasiva: {s['probados']} candidatos probados · {s['encontrados']} canales públicos · "
           f"{s['mensajes_nuevos']} mensajes nuevos", color=C.GRN if s["encontrados"] else C.YEL)
    for ch in s["canales"][:15]:
        cprint(f"    @{ch['username']:<30} {ch['mensajes']} leídos · +{ch['nuevos']}", color=C.WHT)

def print_group_history(name, live=True):
    h = tg_group_history(name)
    if live and not h["total"] and not h["channels"]:
        cprint(f"\n  Sin datos locales de «{h['display']}». Buscando canales públicos de Telegram (pasivo)…", color=C.D)
        try:
            _print_discover_summary(tg_discover(name))
        except Exception as e:
            cprint(f"  ⚠ El descubrimiento falló: {e}", color=C.YEL)
        h = tg_group_history(name)
    kind = _kind_of_name(h["display"])
    print(); hr("═")
    cprint("  HISTORIA DEL GRUPO · ", color=C.CYN, bold=True, end="")
    kind_cprint(kind)
    cprint(h["display"], color=C.WHT, bold=True); hr("═")
    if not h["total"] and not h["channels"] and not h["andromeda"]:
        cprint("  Sin datos de Telegram para este grupo (no se encontraron canales públicos con ese nombre).", color=C.YEL)
        return
    cprint(f"  Mensajes: {h['total']} ({h['n_own']} en sus propios canales) · "
           f"primera aparición: {(h['first'] or '?')[:10]} · última: {(h['last'] or '?')[:10]}", color=C.D)
    if h["channels"]:
        print(); cprint("  ── CANALES", color=C.YEL, bold=True)
        for ch in h["channels"][:20]:
            cprint(f"    @{ch['username']:<28} {ch['status']:<11} {ch['n_messages']:>6} msgs"
                   f"  subs: {ch['subscribers'] or '?'}  {truncate(ch['title'] or '', 40)}", color=C.WHT)
    if h["monthly"]:
        print(); cprint("  ── ACTIVIDAD POR MES", color=C.YEL, bold=True)
        mx = max(n for _, n in h["monthly"])
        for mth, n in h["monthly"][-24:]:
            cprint(f"    {mth}  {_bar(n, mx):<30} {n}", color=C.CYN)
    if h["heat"]:
        print(); cprint("  ── DÍA × HORA (UTC)", color=C.YEL, bold=True)
        mx = max(h["heat"].values()); shades = " ░▒▓█"
        cprint("          " + "".join(f"{hh:02d}"[0] if hh % 3 == 0 else " " for hh in range(24)) + "   (hora, cada 3 h)", color=C.D)
        for dw, nm in zip([1, 2, 3, 4, 5, 6, 0], ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]):
            row = "".join(shades[min(4, int(4 * h["heat"].get((dw, hh), 0) / mx + (0.99 if h["heat"].get((dw, hh), 0) else 0)))] for hh in range(24))
            cprint(f"    {nm}   {row}", color=C.CYN)
    if h["peaks"]:
        print(); cprint("  ── PICOS", color=C.YEL, bold=True)
        for d, n in h["peaks"]: cprint(f"    {d}  {n} mensajes", color=C.WHT)
    if h["events"]:
        print(); cprint("  ── LÍNEA DE TIEMPO", color=C.YEL, bold=True)
        for d, label in h["events"][:40]: cprint(f"    {(d or '?')[:10]}  {label}", color=C.WHT)
    labels = {"hashtag": "HASHTAGS / OPERACIONES", "domain": "DOMINIOS", "ip": "IPs", "cve": "CVE", "country": "PAÍSES MENCIONADOS"}
    for k, lab in labels.items():
        vals = h["iocs"].get(k)
        if vals:
            print(); cprint(f"  ── {lab}", color=C.YEL, bold=True)
            cprint("    " + " · ".join(f"{(defang(v) if k in ('ip','domain') else v)} ({n})" for v, n in vals), color=C.WHT)
    if h["comentions"]:
        print(); cprint("  ── GRUPOS CO-MENCIONADOS", color=C.YEL, bold=True)
        cprint("    " + " · ".join(f"{gn} ({n})" for _, gn, n in h["comentions"]), color=C.WHT)
    if h["discovered"]:
        print(); cprint("  ── CANALES CITADOS EN MENSAJES (aún sin revisar)", color=C.YEL, bold=True)
        cprint("    " + " · ".join(f"@{u} ({n})" for u, n, _ in h["discovered"][:12]), color=C.WHT)
    if h["titles"] and len(h["titles"]) > 1:
        print(); cprint("  ── CAMBIOS DE NOMBRE DE CANALES", color=C.YEL, bold=True)
        for t in h["titles"]: cprint(f"    {(t['seen_at'] or '')[:10]}  @{t['username']}: {t['title']}", color=C.WHT)
    if h["andromeda"]:
        print(); cprint("  ── ANDRÓMEDA (solo lectura)", color=C.YEL, bold=True)
        for fn, d in h["andromeda"].items():
            cprint(f"    {fn}: {d['n']} registros · {d['n_ips']} IPs", color=C.WHT)
            if d["ips"]: cprint("      " + ", ".join(defang(i) for i in d["ips"][:10]), color=C.D)
    if h["other_sources"]:
        print(); cprint("  ── OTRAS FUENTES DEL TOOLKIT", color=C.YEL, bold=True)
        for o in h["other_sources"]:
            cprint(f"    {SOURCES.get(o['source'], Source()).name}: {o['n']} evidencias · desde {(o['first'] or '')[:10]}", color=C.D)
    if h["recent"]:
        print(); cprint("  ── ÚLTIMOS MENSAJES", color=C.YEL, bold=True)
        for m in h["recent"][:8]:
            cprint(f"    {(m['posted_at'] or '')[:16]}  @{m['channel']}: {truncate(m['text'] or '', 110)}", color=C.D)
    print()
    cprint("  " + DISCLAIMER, color=C.D)
    if not h["known"]:
        cprint("  Los canales hallados por nombre pueden ser imitaciones: verifica el canal antes de atribuir nada.", color=C.YEL)

def menu_telegram():
    while True:
        banner(); hr("═"); cprint("  TELEGRAM PASIVO · HISTORIA DE GRUPOS", color=C.CYN, bold=True); hr("═")
        cprint("  1) Actualizar canales (descarga pasiva y despacio)", color=C.WHT)
        cprint("  2) Estado de la base de Telegram", color=C.WHT)
        cprint("  3) Historia de un grupo (si no lo tienes, lo busca en Telegram)", color=C.WHT)
        cprint("  4) Lista de grupos con actividad", color=C.WHT)
        cprint("  5) Importar/refrescar lista de canales desde el archivo", color=C.WHT)
        cprint("  6) Añadir canales citados en mensajes (descubiertos)", color=C.WHT)
        cprint("  7) VER MENSAJES (estilo Andrómeda: alertas, tabla, estadísticas)", color=C.GRN)
        cprint("  0) Volver", color=C.D)
        sel = input_prompt("  > ")
        if sel == "0": return
        try:
            if sel == "1":
                lim = input_prompt("  Máx. canales [Enter = todos] > ") or "todos"
                pg = input_prompt("  Páginas por canal [Enter = todas] > ") or "todas"
                cprint("  Descargando en modo pasivo… (Ctrl+C para parar)\n", color=C.D)
                def prog(canal, status, new, err):
                    col = C.GRN if status == "ok" else (C.YEL if status in ("sin_preview", "vacio") else C.RED)
                    cprint(f"    @{canal:<30} {status:<11} +{new} mensajes", color=col)
                s = tg_update(limit=None if (lim.lower() in ("todos", "all", "t") or not lim.isdigit()) else int(lim),
                              pages=int(pg) if pg.isdigit() else 0, workers=0, on_progress=prog)
                cprint(f"\n  Resumen: {s}", color=C.GRN)
                input_prompt("  Enter…")
            elif sel == "2":
                for k, v in tg_stats().items(): cprint(f"  {k:<12} {v}", color=C.WHT)
                input_prompt("\n  Enter…")
            elif sel == "3":
                q = input_prompt("  Grupo (p.ej. KillNet) > ")
                if q: print_group_history(q)
                input_prompt("\n  Enter…")
            elif sel == "4":
                for key, d in tg_groups_overview(60):
                    kind_cprint(_kind_of_name(d["display"]))
                    cprint(f"{d['display']:<28} {d['canales']:>3} canales · {d['propios']:>6} msgs propios · {d['menciones']:>6} menciones", color=C.WHT)
                input_prompt("\n  Enter…")
            elif sel == "5":
                added, total = tg_import_channels()
                cprint(f"  {total} canales en {TG_CHANNELS_PATH} · {added} nuevos registrados.", color=C.GRN)
                input_prompt("  Enter…")
            elif sel == "6":
                n = input_prompt("  ¿Cuántos canales citados añadir? [0 = todos] > ") or "0"
                moved = tg_promote_discovered(int(n) if n.isdigit() else 0)
                cprint(f"  {moved} canales añadidos como pendientes. Ejecuta la opción 1 para leerlos.", color=C.GRN)
                input_prompt("  Enter…")
            elif sel == "7":
                menu_feed()
        except KeyboardInterrupt:
            print(); continue
        except Exception as e:
            cprint(f"  Error: {e}", color=C.RED); traceback.print_exc(); input_prompt("  Enter…")

# ==============================================================================
# FUENTES
# ==============================================================================

SOURCES: dict = {}

def register_source(cls):
    SOURCES[cls.slug] = cls()
    return cls

class Source:
    slug = "base"; name = "Base"; description = ""; category = MODE_CRIME; enabled = True
    evidence_only = False
    full_scan = False
    categories = None
    archived = False
    archive_note = ""
    def applies(self, mode):
        return self.category == mode or bool(self.categories and mode in self.categories)
    def search(self, query, limit=25): raise NotImplementedError

@register_source
class WikidataSource(Source):
    slug = "wikidata"; name = "Wikidata"; category = MODE_CRIME; categories = (MODE_CRIME, MODE_CYBER)
    description = "Wikidata (búsqueda de entidades + detalles SPARQL)."
    api = "https://www.wikidata.org/w/api.php"
    endpoint = "https://query.wikidata.org/sparql"
    langs = ("es", "en", "pt", "fr")
    def _find(self, lang, query, limit):
        raw = http_get(self.api, params={
            "action": "wbsearchentities", "search": query, "language": lang, "uselang": lang,
            "type": "item", "limit": min(limit, 50), "format": "json"})
        return json.loads(raw).get("search", [])
    def _details(self, qids):
        if not qids: return {}
        safe_qids = []
        for q in qids:
            if isinstance(q, str) and re.fullmatch(r"Q\d+", q):
                n = int(q[1:])
                safe_qids.append(f"Q{n}")
        assert all(re.fullmatch(r"Q\d+", q) for q in safe_qids), "QID no validado llegó a SPARQL"
        if not safe_qids:
            return {}
        values = " ".join(f"wd:{q}" for q in safe_qids)
        sparql = """
        SELECT ?item ?instanceLabel ?countryLabel WHERE {
          VALUES ?item { %s }
          OPTIONAL { ?item wdt:P31 ?instance }
          OPTIONAL { ?item wdt:P17 ?c1 }
          OPTIONAL { ?item wdt:P495 ?c2 }
          BIND(COALESCE(?c1, ?c2) AS ?country)
          SERVICE wikibase:label { bd:serviceParam wikibase:language "es,en". }
        }""" % values
        try:
            raw = http_get(self.endpoint, params={"query": sparql, "format": "json"},
                           headers={"Accept": "application/sparql-results+json"})
            data = json.loads(raw)
        except Exception:
            return {}
        det = {}
        for b in data.get("results", {}).get("bindings", []):
            qid = b.get("item", {}).get("value", "").rsplit("/", 1)[-1]
            d = det.setdefault(qid, {"inst": [], "country": None})
            inst = b.get("instanceLabel", {}).get("value")
            if inst and inst not in d["inst"]: d["inst"].append(inst)
            if not d["country"]: d["country"] = b.get("countryLabel", {}).get("value")
        return det
    def search(self, query, limit=25):
        hits = fan_out(self._find, [(l, query, limit) for l in self.langs], 4)
        found = {}
        for h in hits:
            if h.get("id") and h["id"] not in found: found[h["id"]] = h
        qids = list(found)[:limit]
        det = self._details(qids)
        out = []
        for qid in qids:
            h = found[qid]; d = det.get(qid, {"inst": [], "country": None})
            insts = d["inst"]
            is_person = any(w in i.lower() for i in insts for w in ("human", "person", "humano", "persona"))
            typ = "person" if is_person else ("org" if insts else "unknown")
            label = h.get("label") or qid
            desc = h.get("description")
            out.append({"name": label, "type": typ,
                "description": " | ".join(x for x in (", ".join(insts[:3]), desc, d["country"]) if x),
                "url": h.get("concepturi") or f"https://www.wikidata.org/wiki/{qid}",
                "title": f"Wikidata · {qid}", "snippet": desc or ", ".join(insts[:3]),
                "qid": qid, "country": d["country"],
                "aliases": [h["match"]["text"]] if h.get("match", {}).get("type") == "alias" else None})
        return out

@register_source
class WikipediaSource(Source):
    slug = "wikipedia"; name = "Wikipedia"; category = MODE_CRIME; categories = (MODE_CRIME, MODE_CYBER)
    description = "Wikipedia 5 idiomas."
    langs = ("es", "en", "pt", "fr", "it")
    def _one(self, lang, query, per_lang):
        raw = http_get(f"https://{lang}.wikipedia.org/w/api.php", params={
            "action": "query", "list": "search", "srsearch": query,
            "format": "json", "srlimit": per_lang})
        out = []
        for h in json.loads(raw).get("query", {}).get("search", []):
            title = h.get("title") or ""
            snip = clean_html(h.get("snippet", ""))
            out.append({"name": title, "type": "unknown", "description": snip,
                "url": f"https://{lang}.wikipedia.org/wiki/{urllib.parse.quote(title)}",
                "title": f"Wikipedia ({lang})", "snippet": snip})
        return out
    def search(self, query, limit=25):
        per_lang = max(3, limit // len(self.langs))
        return fan_out(self._one, [(l, query, per_lang) for l in self.langs], len(self.langs))

@register_source
class GdeltSource(Source):
    slug = "gdelt"; name = "GDELT"; category = MODE_CRIME; categories = (MODE_CRIME, MODE_CYBER); evidence_only = True
    description = "GDELT DOC API."
    endpoint = "https://api.gdeltproject.org/api/v2/doc/doc"
    def search(self, query, limit=25):
        params = {"query": f'"{query}"', "mode": "artlist", "format": "json",
            "maxrecords": min(limit, 100), "timespan": "3m", "sort": "hybridrel"}
        headers = {
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0",
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "en-US,en;q=0.9,es;q=0.8",
            "Referer": "https://www.gdeltproject.org/",
        }
        raw = http_get(self.endpoint, params=params, headers=headers, timeout=15, retries=1)
        if not raw or not raw.strip(): return []
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            snippet = clean_html(raw)[:120]
            raise RuntimeError(f"respuesta no JSON (¿límite GDELT?): {snippet}")
        out = []
        for a in data.get("articles", []):
            title = a.get("title") or ""
            if not match_words(query, title): continue
            out.append({"name": title[:140] or query, "type": "unknown",
                "description": title, "url": a.get("url", ""),
                "title": f"{a.get('domain','')} · {a.get('seendate','')}", "snippet": title})
        return out

@register_source
class GoogleNewsSource(Source):
    slug = "googlenews"; name = "Google News"; category = MODE_CRIME; categories = (MODE_CRIME, MODE_CYBER); evidence_only = True
    description = "Google News RSS."
    locales = [("es","ES"),("en","US"),("en","GB")]
    def _one(self, hl, gl, query, per):
        params = {"q": query, "hl": f"{hl}-{gl}", "gl": gl, "ceid": f"{gl}:{hl}"}
        raw = http_get("https://news.google.com/rss/search", params=params, timeout=30)
        return parse_feed(raw, f"Google News ({gl})")[:per]
    def search(self, query, limit=25):
        per = max(10, limit // len(self.locales))
        return fan_out(self._one, [(hl, gl, query, per) for hl, gl in self.locales],
                       len(self.locales))[:limit]

def _dedupe(rows, limit):
    seen = set(); out = []
    for r in rows:
        k = r.get("url") or r.get("name")
        if k in seen: continue
        seen.add(k); out.append(r)
    return out[:limit] if limit else out

@register_source
class OfficialRssSource(Source):
    slug = "rss"; name = "RSS oficiales + OSINT"; category = MODE_CRIME
    evidence_only = True; full_scan = True
    description = "DOJ, FBI, ONU, Europol, DEA, ICE, medios MX/LatAm/US."
    feeds = [
        ("DOJ","https://www.justice.gov/news/rss"),("FBI","https://www.fbi.gov/feeds/press-releases/rss.xml"),
        ("UN News","https://news.un.org/feed/subscribe/en/news/all/rss.xml"),
        ("Europol","https://www.europol.europa.eu/cms/api/rss.xml"),
        ("UNODC","https://www.unodc.org/unodc/en/rss.xml"),
        ("DEA","https://www.dea.gov/rss.xml"),("ICE","https://www.ice.gov/rss/news"),
        ("InSight Crime","https://insightcrime.org/feed/"),("Bellingcat","https://www.bellingcat.com/feed/"),
        ("OCCRP","https://www.occrp.org/en/feed"),("ICIJ","https://www.icij.org/feed/"),
        ("Animal Político","https://animalpolitico.com/feed/"),("Proceso","https://www.proceso.com.mx/feed/"),
        ("Milenio","https://www.milenio.com/rss"),("Aristegui","https://aristeguinoticias.com/feed/"),
        ("Sin Embargo","https://www.sinembargo.mx/feed"),("El Tiempo CO","https://www.eltiempo.com/rss/colombia.xml"),
        ("Infobae","https://www.infobae.com/feeds/rss/"),
        ("Border Report","https://www.borderreport.com/feed/"),
    ]
    def _one_feed(self, feed_name, url, query):
        raw = http_get(url, timeout=20)
        return [it for it in parse_feed(raw, feed_name)
                if match_words(query, it["name"] + " " + it["snippet"])]
    def search(self, query, limit=25):
        out = fan_out(self._one_feed, [(n, u, query) for n, u in self.feeds], 10)
        return _dedupe(out, 0)

@register_source
class FbiWantedSource(Source):
    slug = "fbi"; name = "FBI Wanted"; category = MODE_CRIME
    description = "Personas buscadas por el FBI."
    endpoint = "https://api.fbi.gov/wanted/v1/list"
    def search(self, query, limit=25):
        raw = http_get(self.endpoint, params={"title": query, "pageSize": min(limit, 50)})
        data = json.loads(raw)
        items = data.get("items", []) if isinstance(data, dict) else []
        out = []
        for it in items:
            name = it.get("title") or "?"
            desc = clean_html(it.get("description") or "")[:300]
            out.append({"name": name, "type": "person", "description": desc,
                "url": it.get("url") or "https://www.fbi.gov/wanted",
                "title": f"FBI Wanted · {name}", "snippet": desc})
        return out

@register_source
class InterpolSource(Source):
    slug = "interpol"; name = "Interpol"; category = MODE_CRIME
    description = "Notificaciones rojas públicas."
    endpoint = "https://ws-public.interpol.int/notices/v1/red"
    def search(self, query, limit=25):
        raw = http_get(self.endpoint, params={"name": query, "resultPerPage": min(limit, 50)},
                       headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0",
                                "Accept": "application/json", "Accept-Language": "en"})
        data = json.loads(raw)
        out = []
        for n in data.get("_embedded", {}).get("notices", []):
            full = f"{n.get('forename','')} {n.get('name','')}".strip() or "?"
            nat = ", ".join(n.get("nationalities") or [])
            out.append({"name": full, "type": "person",
                "description": f"Nacionalidades: {nat}" if nat else "",
                "url": n.get("_links", {}).get("self", {}).get("href", ""),
                "title": f"Interpol Red · {full}", "snippet": ""})
        return out

def _fresh(path, max_age=86400):
    return os.path.exists(path) and (time.time() - os.path.getmtime(path)) < max_age

@register_source
class UnSanctionsSource(Source):
    slug = "un"; name = "ONU"; category = MODE_CRIME; full_scan = True
    description = "Lista consolidada de sanciones del Consejo de Seguridad (con alias)."
    endpoint = "https://scsanctions.un.org/resources/xml/en/consolidated.xml"
    _idx = None; _idx_mtime = None; _lock = Lock()
    def _ensure_cache(self):
        if _fresh(UN_CACHE_PATH): return
        try:
            raw = http_get(self.endpoint, raw=True, use_cache=False, timeout=120)
            with open(UN_CACHE_PATH, "wb") as f: f.write(raw)
        except Exception as e:
            if not os.path.exists(UN_CACHE_PATH):
                raise RuntimeError(f"no se pudo descargar la lista ONU: {e}")
    def _index(self):
        mt = os.path.getmtime(UN_CACHE_PATH)
        with UnSanctionsSource._lock:
            if UnSanctionsSource._idx is not None and UnSanctionsSource._idx_mtime == mt:
                return UnSanctionsSource._idx
            root = ET.parse(UN_CACHE_PATH).getroot()
            idx = []
            for tag in ("INDIVIDUAL", "ENTITY"):
                for node in root.iter(tag):
                    chunks = []
                    for field in ("FIRST_NAME","SECOND_NAME","THIRD_NAME","FOURTH_NAME"):
                        t = node.findtext(field)
                        if t: chunks.append(t.strip())
                    if tag == "ENTITY":
                        t = node.findtext("FIRST_NAME")
                        chunks = [t.strip()] if t else chunks
                    main = " ".join(chunks)
                    aliases = [a.text.strip() for a in node.iter("ALIAS_NAME") if a.text and a.text.strip()]
                    idx.append({"main": main, "aliases": aliases, "type": "person" if tag == "INDIVIDUAL" else "org",
                        "dataid": node.findtext("DATAID") or "",
                        "program": node.findtext("UN_LIST_TYPE") or "",
                        "ref": node.findtext("REFERENCE_NUMBER") or "",
                        "listed": node.findtext("LISTED_ON") or ""})
            UnSanctionsSource._idx = idx; UnSanctionsSource._idx_mtime = mt
            return idx
    def search(self, query, limit=25):
        self._ensure_cache()
        out = []
        for e in self._index():
            if not any(match_words(query, n) for n in [e["main"]] + e["aliases"]): continue
            out.append({"name": e["main"][:120], "type": e["type"],
                "description": f"ONU CS · {e['ref']} · {e['program']}".strip(" ·"),
                "url": "https://www.un.org/securitycouncil/content/un-sc-consolidated-list",
                "title": f"UN SC · {e['ref'] or e['dataid']}",
                "snippet": ("Alias: " + ", ".join(e["aliases"][:6])) if e["aliases"] else e["main"][:300],
                "aliases": e["aliases"][:10],
                "sanction": {"list": "ONU CS", "program": e["program"] or e["ref"], "date": e["listed"]}})
            if len(out) >= limit: break
        return out

@register_source
class OfacSource(Source):
    slug = "ofac"; name = "OFAC SDN"; category = MODE_CRIME; full_scan = True
    description = "Lista SDN del Tesoro de EE.UU. (esquema legacy y enhanced)."
    endpoint = "https://sanctionslistservice.ofac.treas.gov/api/PublicationPreview/exports/SDN.XML"
    _idx = None; _idx_mtime = None; _lock = Lock()
    def _ensure_cache(self):
        if _fresh(OFAC_CACHE_PATH): return
        try:
            raw = http_get(self.endpoint, raw=True, use_cache=False, timeout=180)
            with open(OFAC_CACHE_PATH, "wb") as f: f.write(raw)
        except Exception as e:
            if not os.path.exists(OFAC_CACHE_PATH):
                raise RuntimeError(f"no se pudo descargar OFAC SDN: {e}")
    @staticmethod
    def _txt(node, tag):
        for ch in node:
            if _local(ch.tag) == tag and ch.text: return ch.text.strip()
        return ""
    def _index(self):
        mt = os.path.getmtime(OFAC_CACHE_PATH)
        with OfacSource._lock:
            if OfacSource._idx is not None and OfacSource._idx_mtime == mt:
                return OfacSource._idx
            root = ET.parse(OFAC_CACHE_PATH).getroot()
            idx = []
            for ent in root.iter():
                lt = _local(ent.tag)
                if lt == "sdnEntry":
                    main = f"{self._txt(ent,'firstName')} {self._txt(ent,'lastName')}".strip()
                    names = [main] if main else []
                    programs = []
                    for ch in ent:
                        n = _local(ch.tag)
                        if n == "akaList":
                            for aka in ch:
                                a = f"{self._txt(aka,'firstName')} {self._txt(aka,'lastName')}".strip()
                                if a: names.append(a)
                        elif n == "programList":
                            programs = [p.text.strip() for p in ch if p.text and p.text.strip()]
                    typ = "person" if self._txt(ent, "sdnType").lower() == "individual" else "org"
                elif lt == "entity":
                    names = [d.text.strip() for d in ent.iter() if _local(d.tag) == "formattedFullName" and d.text]
                    programs = [d.text.strip() for d in ent.iter() if _local(d.tag) == "sanctionsProgram" and d.text]
                    et = " ".join((d.text or "") for d in ent.iter() if _local(d.tag) == "entityType").lower()
                    typ = "person" if "individual" in et else "org"
                else:
                    continue
                if names:
                    idx.append({"names": names, "type": typ, "programs": programs})
            OfacSource._idx = idx; OfacSource._idx_mtime = mt
            return idx
    def search(self, query, limit=25):
        self._ensure_cache()
        out = []
        for e in self._index():
            if not any(match_words(query, n) for n in e["names"]): continue
            prog = ", ".join(e["programs"][:6])
            out.append({"name": e["names"][0][:120], "type": e["type"],
                "description": f"OFAC SDN · {prog}".strip(" ·"),
                "url": "https://sanctionssearch.ofac.treas.gov/",
                "title": f"OFAC SDN · {e['names'][0][:60]}",
                "snippet": ("Alias: " + ", ".join(e["names"][1:6])) if len(e["names"]) > 1 else prog,
                "aliases": e["names"][1:10],
                "sanction": {"list": "OFAC SDN", "program": prog, "date": None}})
            if len(out) >= limit: break
        return out

@register_source
class OpenSanctionsLocalSource(Source):
    slug = "opensanctions"; name = "OpenSanctions (local)"; category = MODE_CRIME; full_scan = True
    description = "Volcado local con tema crimen (menú 7 / --download-opensanctions)."
    def search(self, query, limit=25):
        if not os.path.exists(OPENSANCTIONS_PATH): return []
        out = []
        with open(OPENSANCTIONS_PATH, "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                try: ent = json.loads(line)
                except ValueError: continue
                props = ent.get("properties", {})
                names = (props.get("name") or []) + (props.get("alias") or [])
                if not any(match_words(query, n) for n in names): continue
                topics = props.get("topics") or []
                caption = ent.get("caption") or (names[0] if names else "?")
                row = {"name": caption[:120],
                    "type": "person" if ent.get("schema") == "Person" else "org",
                    "description": f"OpenSanctions · {ent.get('schema','')} · {', '.join(topics[:4])}",
                    "url": f"https://www.opensanctions.org/entities/{ent.get('id','')}/",
                    "title": f"OpenSanctions · {caption[:60]}",
                    "snippet": ("Alias: " + ", ".join(names[1:6])) if len(names) > 1 else "",
                    "aliases": names[1:10]}
                if any(t.startswith("sanction") for t in topics):
                    row["sanction"] = {"list": "OpenSanctions", "program": ", ".join(topics[:4]), "date": None}
                out.append(row)
                if len(out) >= limit: break
        return out

# ==============================================================================
# CIBERATAQUES
# ==============================================================================

@register_source
class CyberRansomwareLiveSource(Source):
    slug = "cyber_ransomware"; name = "Ransomware.live"; category = MODE_CYBER
    evidence_only = True; full_scan = True
    description = "Víctimas recientes de ransomware."
    endpoint = "https://api.ransomware.live/v2/recentvictims"
    def search(self, query, limit=25):
        data = json.loads(http_get(self.endpoint, timeout=30))
        items = data if isinstance(data, list) else []
        out = []
        for it in items:
            group = (it.get("group") or "").strip()
            victim = (it.get("victim") or "").strip()
            country = (it.get("country") or "").strip()
            sector = (it.get("activity") or "").strip()
            blob = group + " " + victim + " " + country + " " + sector + " " + (it.get("description") or "")
            if not match_words(query, blob): continue
            name = f"{group} → {victim}" if victim else group
            out.append({"name": name[:140], "type": "org",
                "description": f"Grupo: {group} · Víctima: {victim} · País: {country} · Sector: {sector}",
                "url": f"https://www.ransomware.live/group/{urllib.parse.quote(group)}" if group else "https://www.ransomware.live/",
                "title": f"Ransomware.live · {group}", "snippet": (it.get("description") or "")[:300],
                "country": country or None})
            if len(out) >= limit: break
        return out

@register_source
class CyberRansomwatchSource(Source):
    slug = "cyber_ransomwatch"; name = "Ransomwatch (archivo)"; category = MODE_CYBER
    evidence_only = True; full_scan = True
    archived = True
    archive_note = "Proyecto upstream congelado desde jun-2025 · datos ene-2020 → jun-2025"
    description = ("Archivo histórico ene-2020→jun-2025. El proyecto upstream está congelado "
                   "desde junio de 2025; NO cubre fechas posteriores.")
    endpoint = "https://raw.githubusercontent.com/joshhighet/ransomwatch/main/posts.json"
    def search(self, query, limit=25):
        data = json.loads(http_get(self.endpoint, timeout=45))
        items = data if isinstance(data, list) else []
        out = []
        for it in items:
            group = (it.get("group_name") or "").strip()
            post = (it.get("post_title") or "").strip()
            desc = (it.get("description") or "")
            if not match_words(query, group + " " + post + " " + desc): continue
            out.append({"name": f"{group} → {post}"[:140], "type": "org",
                "description": f"[archivo] Grupo: {group} · {post}",
                "url": "https://ransomwatch.telemetry.ltd/",
                "title": f"Ransomwatch · {group} · {(it.get('discovered') or '')[:10]}",
                "snippet": desc[:300]})
            if len(out) >= limit: break
        return out

@register_source
class CyberRansomlookSource(Source):
    slug = "cyber_ransomlook"; name = "RansomLook"; category = MODE_CYBER; full_scan = True
    description = "Tracker RansomLook con mirrors."
    endpoints = ("https://www.ransomlook.io/api/groups", "https://raw.githubusercontent.com/RansomLook/RansomLook/main/docs/groups.json")
    def search(self, query, limit=25):
        data, last = None, None
        for ep in self.endpoints:
            try: data = json.loads(http_get(ep, timeout=30, retries=1)); break
            except Exception as e: last = e
        if data is None: raise last or RuntimeError("sin datos")
        items = data if isinstance(data, list) else (list(data.keys()) if isinstance(data, dict) else [])
        out = []
        for it in items:
            if isinstance(it, str): name, desc, meta = it, "", ""
            elif isinstance(it, dict): name, desc, meta = it.get("name") or "", it.get("description") or "", it.get("meta") or ""
            else: continue
            if not match_words(query, name + " " + desc): continue
            out.append({"name": name, "type": "org",
                "description": desc[:300] if desc else "Grupo ransomware",
                "url": meta if isinstance(meta, str) and safe_url(meta) else "https://www.ransomlook.io/group/" + urllib.parse.quote(name),
                "title": f"RansomLook · {name}", "snippet": desc[:300]})
            if len(out) >= limit: break
        return out

@register_source
class CyberCisaKevSource(Source):
    slug = "cyber_cisa"; name = "CISA KEV"; category = MODE_CYBER; full_scan = True
    description = "CISA Known Exploited Vulnerabilities."
    endpoint = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    def search(self, query, limit=25):
        data = json.loads(http_get(self.endpoint, timeout=45))
        vulns = data.get("vulnerabilities", []) if isinstance(data, dict) else []
        out = []
        for v in vulns:
            cve = v.get("cveID") or ""
            vendor = v.get("vendorProject") or ""
            product = v.get("product") or ""
            name_v = v.get("vulnerabilityName") or ""
            desc = v.get("shortDescription") or ""
            if not match_words(query, cve + " " + vendor + " " + product + " " + name_v + " " + desc): continue
            out.append({"name": f"{cve} · {vendor} {product}".strip(), "type": "unknown",
                "description": f"{name_v} | {desc[:300]}",
                "url": f"https://nvd.nist.gov/vuln/detail/{urllib.parse.quote(cve)}",
                "title": f"CISA KEV · due {v.get('dueDate','')}",
                "snippet": (v.get("requiredAction") or "")[:200]})
            if len(out) >= limit: break
        return out

@register_source
class CyberUrlhausSource(Source):
    slug = "cyber_urlhaus"; name = "URLhaus"; category = MODE_CYBER
    evidence_only = True; full_scan = True
    description = "URLs maliciosas recientes (abuse.ch)."
    endpoints = ("https://urlhaus.abuse.ch/downloads/csv_recent/", "https://urlhaus.abuse.ch/downloads/json_recent/")
    def _items(self):
        last = None
        for ep in self.endpoints:
            try:
                raw = http_get(ep, timeout=45, retries=1)
                if "json" in ep:
                    data = json.loads(raw); items = []
                    if isinstance(data, dict):
                        for k, v in data.items():
                            if isinstance(v, list): items.extend(v)
                    elif isinstance(data, list): items = data
                    return items
                items = []
                for row in csv.reader([ln for ln in raw.splitlines() if ln.strip() and not ln.startswith("#")]):
                    if len(row) >= 7:
                        items.append({"url": row[2], "date_added": row[1], "threat": row[5], "tags": [t for t in row[6].split(",") if t],
                                      "host": urllib.parse.urlparse(row[2]).hostname or ""})
                return items
            except Exception as e:
                last = e
        raise last or RuntimeError("sin datos")
    def search(self, query, limit=25):
        items = self._items()
        out = []
        for it in items:
            if not isinstance(it, dict): continue
            url = it.get("url") or ""
            tags = it.get("tags") or []
            if not isinstance(tags, list): tags = [str(tags)]
            threat = it.get("threat") or ""
            host = it.get("host") or ""
            blob = url + " " + " ".join(tags) + " " + threat + " " + host
            if not match_words(query, blob): continue
            out.append({"name": host or url[:120], "type": "unknown",
                "description": f"Threat: {threat} · Tags: {', '.join(tags)}",
                "url": "https://urlhaus.abuse.ch/browse/",
                "title": f"URLhaus · {(it.get('date_added') or '')[:10]}",
                "snippet": url.replace("http", "hxxp", 1)})
            if len(out) >= limit: break
        return out

@register_source
class CyberFeodoSource(Source):
    slug = "cyber_feodo"; name = "Feodo Tracker"; category = MODE_CYBER
    evidence_only = True; full_scan = True
    description = "IPs C2 de botnets (abuse.ch)."
    endpoint = "https://feodotracker.abuse.ch/downloads/ipblocklist.json"
    def search(self, query, limit=25):
        data = json.loads(http_get(self.endpoint, timeout=30))
        items = data if isinstance(data, list) else []
        out = []
        for it in items:
            ip = it.get("ip_address") or ""
            port = it.get("port") or ""
            malware = it.get("malware") or ""
            status = it.get("status") or ""
            if not match_words(query, ip + " " + str(port) + " " + malware + " " + status): continue
            out.append({"name": f"{ip}:{port}" if port else ip, "type": "unknown",
                "description": f"Malware: {malware} · Estado: {status}",
                "url": f"https://feodotracker.abuse.ch/browse/host/{urllib.parse.quote(ip)}/" if ip else "https://feodotracker.abuse.ch/",
                "title": f"Feodo · {malware}", "snippet": ""})
            if len(out) >= limit: break
        return out

@register_source
class CyberMitreSource(Source):
    slug = "cyber_mitre"; name = "MITRE ATT&CK"; category = MODE_CYBER; full_scan = True
    description = "Grupos APT, técnicas, software y campañas."
    _cache = None; _lock = Lock()
    def _load(self):
        with CyberMitreSource._lock:
            if CyberMitreSource._cache is not None: return CyberMitreSource._cache
            c = _json_cache_load(MITRE_CACHE_PATH, 7 * 86400)
            if c is not None: CyberMitreSource._cache = c; return c
            url = "https://raw.githubusercontent.com/mitre/cti/master/enterprise-attack/enterprise-attack.json"
            try:
                data = json.loads(http_get(url, timeout=120, retries=1))
                objects = []
                for o in (data.get("objects", []) if isinstance(data, dict) else []):
                    if o.get("revoked") or o.get("x_mitre_deprecated") or o.get("type") not in ("intrusion-set", "malware", "tool", "campaign"): continue
                    objects.append({"type": o.get("type"), "name": o.get("name"), "description": (o.get("description") or "")[:800], "aliases": o.get("aliases") or [],
                                    "external_references": [r for r in (o.get("external_references") or []) if r.get("source_name") == "mitre-attack"][:1]})
                try:
                    with open(MITRE_CACHE_PATH, "w", encoding="utf-8") as f: json.dump(objects, f, ensure_ascii=False)
                except OSError: pass
            except Exception:
                if not os.path.exists(MITRE_CACHE_PATH): raise
                with open(MITRE_CACHE_PATH, encoding="utf-8") as f: objects = json.load(f)       # sin red: copia antigua
            CyberMitreSource._cache = objects
            return objects
    def search(self, query, limit=25):
        out = []
        for o in self._load():
            if o.get("revoked") or o.get("x_mitre_deprecated"): continue
            typ = o.get("type", "")
            if typ not in ("intrusion-set", "malware", "tool", "campaign"): continue
            name = o.get("name") or ""
            desc = o.get("description") or ""
            aliases = o.get("aliases") or []
            if not match_words(query, name + " " + " ".join(aliases) + " " + desc[:300]): continue
            url = ""
            for r in (o.get("external_references") or []):
                if r.get("source_name") == "mitre-attack":
                    url = r.get("url") or ""; break
            out.append({"name": name, "type": "org" if typ == "intrusion-set" else "unknown",
                "description": desc[:300] if desc else typ,
                "url": url or "https://attack.mitre.org/",
                "title": f"MITRE ATT&CK · {typ}",
                "snippet": f"Alias: {', '.join(aliases[:5])}" if aliases else typ,
                "aliases": [a for a in aliases if a != name][:10]})
            if len(out) >= limit: break
        return out

@register_source
class CyberRssSource(Source):
    slug = "cyber_rss"; name = "Prensa ciberseguridad"; category = MODE_CYBER
    evidence_only = True; full_scan = True
    description = "46 feeds: THN, Bleeping, Krebs, Record, vendor blogs, hacktivismo (RSS y Atom)."
    feeds = [
        ("Krebs on Security", "https://krebsonsecurity.com/feed/"),
        ("The Hacker News", "https://feeds.feedburner.com/TheHackersNews"),
        ("BleepingComputer", "https://www.bleepingcomputer.com/feed/"),
        ("The Record", "https://therecord.media/feed/"),
        ("Dark Reading", "https://www.darkreading.com/rss.xml"),
        ("SecurityWeek", "https://www.securityweek.com/feed/"),
        ("Security Affairs", "https://securityaffairs.com/feed"),
        ("HackRead", "https://www.hackread.com/feed/"),
        ("GBHackers", "https://gbhackers.com/feed/"),
        ("CyberScoop", "https://cyberscoop.com/feed/"),
        ("The Cyber Express", "https://thecyberexpress.com/feed/"),
        ("Help Net Security", "https://www.helpnetsecurity.com/view/news/feed/"),
        ("Risky Business", "https://risky.biz/feeds/risky-business-news/"),
        ("Schneier on Security", "https://www.schneier.com/feed/atom/"),
        ("Check Point Research", "https://research.checkpoint.com/feed/"),
        ("Cisco Talos", "https://blog.talosintelligence.com/rss/"),
        ("CrowdStrike", "https://www.crowdstrike.com/en-us/blog/feed"),
        ("Recorded Future", "https://www.recordedfuture.com/feed"),
        ("Securelist (Kaspersky)", "https://securelist.com/feed/"),
        ("Malwarebytes Labs", "https://www.malwarebytes.com/blog/feed/index.xml"),
        ("SentinelLabs", "https://www.sentinelone.com/labs/feed/"),
        ("Palo Alto Unit 42", "https://unit42.paloaltonetworks.com/feed/"),
        ("Group-IB", "https://www.group-ib.com/feed/blogfeed/"),
        ("Sekoia", "https://blog.sekoia.io/feed/"),
        ("EclecticIQ", "https://blog.eclecticiq.com/rss.xml"),
        ("Intezer", "https://intezer.com/feed/"),
        ("Cybereason", "https://www.cybereason.com/blog/rss.xml"),
        ("Bitdefender Labs", "https://www.bitdefender.com/nuxt/api/en-us/rss/labs/"),
        ("ESET WeLiveSecurity", "https://www.welivesecurity.com/feed/"),
        ("Google Project Zero", "https://googleprojectzero.blogspot.com/feeds/posts/default"),
        ("Google TAG", "https://blog.google/threat-analysis-group/rss/"),
        ("Hackmageddon", "https://www.hackmageddon.com/feed/"),
        ("SOCRadar", "https://socradar.io/feed/"),
        ("Flashpoint", "https://flashpoint.io/feed/"),
        ("KELA", "https://ke-la.com/feed/"),
        ("Cyberint", "https://cyberint.com/feed/"),
        ("Intel471", "https://intel471.com/blog/feed"),
        ("BankInfoSecurity", "https://www.bankinfosecurity.com/rss-feeds"),
        ("DarkOwl", "https://www.darkowl.com/feed"),
        ("Bi.Zone", "https://bi.zone/eng/expertise/blog/rss/"),
        ("SOC Prime", "https://socprime.com/feed/"),
        ("Cyber Security News", "https://cybersecuritynews.com/feed/"),
        ("Cofense", "https://cofense.com/feed"),
        ("Permiso", "https://permiso.io/blog/rss.xml"),
        ("Moonlock", "https://moonlock.com/feed"),
        ("Rewterz", "https://rewterz.com/feed"),
    ]
    def _one_feed(self, feed_name, url, query):
        raw = http_get(url, timeout=20)
        return [it for it in parse_feed(raw, feed_name)
                if match_words(query, it["name"] + " " + it["snippet"])]
    def search(self, query, limit=25):
        items = feeds_cached(self.feeds)
        out = [it for it in items if match_words(query, it["name"] + " " + it["snippet"])]
        return _dedupe(out, 0)

@register_source
class TelegramSource(Source):
    slug = "telegram"; name = "Telegram (pasivo)"; category = MODE_CYBER
    evidence_only = True; full_scan = True
    description = ("Base local de Telegram (canales públicos ya escaneados desde el panel /telegram): "
                   "mensajes y canales del grupo buscado.")
    def search(self, query, limit=25):
        return tg_local_evidence(query, limit)

# ==============================================================================
# MOTOR DE BÚSQUEDA
# ==============================================================================

# ===== v1.22: fuentes más robustas y nuevas fuentes =====
MITRE_CACHE_PATH = "mitre_attack_cache.json"
MISP_CACHE_PATH = "misp_galaxy_cache.json"
FEED_CACHE = {}
_FEED_LOCK = Lock()
_SRC_DEAD = {}              # slug -> (hasta_ts, motivo): fuentes con URL retirada (404/410) se saltan 24 h
_SRC_DEAD_TTL = 86400
_LATE_NOTE = {}

def _is_dead_err(msg):
    m = msg or ""
    return any(x in m for x in ("HTTP Error 404", "HTTP Error 410", "404 Not Found", "410 Gone", "HTTP 404", "HTTP 410"))

_LATE_LOCK = Lock()

def _late_store(fut, query, category):
    """Una fuente lenta que termina DESPUÉS del tiempo límite: su resultado se guarda igualmente (aparece al actualizar)."""
    try:
        if fut.cancelled(): return
        slug, res, dt, err = fut.result()
        if err or not res: return
        rows = []
        for r in res:
            r = dict(r); r["source"] = slug; r.setdefault("dict_score", 0); rows.append(r)
        with _LATE_LOCK:                          # una a una: si no, varias variantes crean la misma entidad a la vez
            persist_results(rows, query, category=category)
        _LATE_NOTE[slug] = time.time(); _SEARCH_CACHE.clear()
    except Exception:
        pass

def _fetch_feed(name, url, timeout=10):
    try:
        raw = http_get(url, timeout=timeout, retries=1, use_cache=False)
        items = parse_feed(raw, name)
        with _FEED_LOCK: FEED_CACHE[url] = (time.time(), items)
    except Exception:
        with _FEED_LOCK:
            old = FEED_CACHE.get(url)
            FEED_CACHE[url] = (time.time() - 600, old[1] if old else [])        # un feed caído no frena a los demás; se reintenta en ~5 min

def feeds_cached(feeds, ttl=900, budget=22):
    """Artículos de TODOS los feeds desde caché de memoria (15 min); los que faltan se bajan en paralelo con tope de tiempo."""
    now = time.time()
    need = [(n, u) for n, u in feeds if u not in FEED_CACHE or now - FEED_CACHE[u][0] > ttl]
    if need:
        ex = ThreadPoolExecutor(max_workers=min(16, len(need)))
        try:
            futs = [ex.submit(_fetch_feed, n, u) for n, u in need]
            for _ in _iter_done(futs, budget): pass
        finally:
            ex.shutdown(wait=False, cancel_futures=True)
    out = []
    for n, u in feeds:
        e = FEED_CACHE.get(u)
        if e: out.extend(e[1])
    return out

def _warm_sources():
    """Al arrancar el panel: precarga en segundo plano lo pesado (feeds de prensa, MITRE, MISP) para que la 1ª búsqueda no vaya lenta."""
    time.sleep(2)
    for fn in (lambda: feeds_cached(CyberRssSource.feeds, budget=60), lambda: SOURCES["cyber_mitre"]._load(), lambda: SOURCES["misp_galaxy"]._load()):
        try: fn()
        except Exception: pass

def _json_cache_load(path, max_age):
    if _fresh(path, max_age):
        try:
            with open(path, encoding="utf-8") as f: return json.load(f)
        except Exception: return None
    return None

@register_source
class MispGalaxySource(Source):
    slug = "misp_galaxy"; name = "MISP Galaxy (actores y ransomware)"; category = MODE_CYBER; categories = (MODE_CRIME, MODE_CYBER); full_scan = True
    description = "Actores de amenaza y grupos ransomware con todos sus alias (MISP Galaxy)."
    files = (("threat-actor", "https://raw.githubusercontent.com/MISP/misp-galaxy/main/clusters/threat-actor.json"),
             ("ransomware", "https://raw.githubusercontent.com/MISP/misp-galaxy/main/clusters/ransomware.json"))
    _cache = None; _lock = Lock()
    def _load(self):
        with MispGalaxySource._lock:
            if MispGalaxySource._cache is not None: return MispGalaxySource._cache
            c = _json_cache_load(MISP_CACHE_PATH, 7 * 86400)
            if c is not None: MispGalaxySource._cache = c; return c
            items, last = [], None
            for kind, url in self.files:
                try:
                    data = json.loads(http_get(url, timeout=90, retries=1))
                    for v in (data.get("values") or []):
                        meta = v.get("meta") or {}
                        refs = [r for r in (meta.get("refs") or []) if isinstance(r, str) and safe_url(r)]
                        items.append({"kind": kind, "name": v.get("value") or "", "desc": (v.get("description") or "")[:700],
                                      "syn": [x for x in (meta.get("synonyms") or []) if isinstance(x, str)][:20],
                                      "country": meta.get("country") if isinstance(meta.get("country"), str) else "", "refs": refs[:3]})
                except Exception as e:
                    last = e
            if not items:
                if os.path.exists(MISP_CACHE_PATH):
                    try:
                        with open(MISP_CACHE_PATH, encoding="utf-8") as f: items = json.load(f)
                    except Exception: pass
                if not items: raise last or RuntimeError("sin datos")
            else:
                try:
                    with open(MISP_CACHE_PATH, "w", encoding="utf-8") as f: json.dump(items, f, ensure_ascii=False)
                except OSError: pass
            MispGalaxySource._cache = items
            return items
    def search(self, query, limit=25):
        out = []
        for it in self._load():
            if not it["name"]: continue
            if not match_words(query, it["name"] + " " + " ".join(it["syn"]) + " " + it["desc"][:250]): continue
            out.append({"name": it["name"], "type": "org", "description": (it["desc"] or ("Grupo " + it["kind"]))[:300],
                        "url": (it["refs"][0] if it["refs"] else "https://www.misp-galaxy.org/" + it["kind"] + "/"), "title": "MISP Galaxy · " + it["kind"],
                        "snippet": ("Alias: " + ", ".join(it["syn"][:6])) if it["syn"] else it["kind"],
                        "aliases": [a for a in it["syn"] if a != it["name"]][:15], "country": it["country"]})
            if len(out) >= limit: break
        return out

@register_source
class HackerNewsSource(Source):
    slug = "hn"; name = "Hacker News"; category = MODE_CYBER; categories = (MODE_CRIME, MODE_CYBER); evidence_only = True
    description = "Noticias y discusiones técnicas (Hacker News vía Algolia)."
    def search(self, query, limit=25):
        raw = http_get("https://hn.algolia.com/api/v1/search", params={"query": query, "tags": "story", "hitsPerPage": 25}, timeout=15, retries=1)
        out = []
        for h in (json.loads(raw).get("hits") or []):
            title = h.get("title") or ""
            if not title or not match_words(query, title): continue
            url = h.get("url") or ("https://news.ycombinator.com/item?id=" + str(h.get("objectID")))
            out.append({"name": title[:140], "type": "unknown", "description": title, "url": url,
                        "title": "Hacker News · %s · %s pts" % ((h.get("created_at") or "")[:10], h.get("points") or 0), "snippet": title})
        return out[:limit]

@register_source
class HibpBreachesSource(Source):
    slug = "hibp"; name = "Have I Been Pwned (brechas)"; category = MODE_CYBER; categories = (MODE_CRIME, MODE_CYBER); full_scan = True
    description = "Brechas de datos públicas: empresa, fecha, nº de cuentas y tipo de datos."
    _cache = None; _ts = 0.0; _lock = Lock()
    def _load(self):
        with HibpBreachesSource._lock:
            if HibpBreachesSource._cache is not None and time.time() - HibpBreachesSource._ts < 6 * 3600: return HibpBreachesSource._cache
            data = json.loads(http_get("https://haveibeenpwned.com/api/v3/breaches", headers={"User-Agent": "OsintCrime-OSINT"}, timeout=30, retries=1))
            HibpBreachesSource._cache = data if isinstance(data, list) else []; HibpBreachesSource._ts = time.time()
            return HibpBreachesSource._cache
    def search(self, query, limit=25):
        out = []
        for b in self._load():
            title = b.get("Title") or b.get("Name") or ""
            desc = clean_html(b.get("Description") or "")
            if not match_words(query, title + " " + (b.get("Domain") or "") + " " + desc[:250]): continue
            out.append({"name": title, "type": "org",
                        "description": "Brecha %s: %s cuentas · datos: %s" % (b.get("BreachDate") or "?", format(int(b.get("PwnCount") or 0), ","), ", ".join((b.get("DataClasses") or [])[:6])),
                        "url": "https://haveibeenpwned.com/PwnedWebsites#" + str(b.get("Name") or ""), "title": "HIBP · " + str(b.get("BreachDate") or ""), "snippet": desc[:300]})
            if len(out) >= limit: break
        return out

@register_source
class IcijOffshoreSource(Source):
    slug = "icij"; name = "ICIJ Offshore Leaks"; category = MODE_CRIME; categories = (MODE_CRIME, MODE_CYBER)
    description = "Personas y sociedades en Panama/Pandora/Paradise Papers y similares (ICIJ)."
    def search(self, query, limit=25):
        qs = json.dumps({"q0": {"query": query, "limit": min(limit, 15)}})
        raw = http_get("https://offshoreleaks.icij.org/reconcile", params={"queries": qs}, timeout=20, retries=1)
        res = ((json.loads(raw) or {}).get("q0") or {}).get("result") or []
        out = []
        for r in res:
            nm = r.get("name") or ""
            if not nm: continue
            try: sc = float(r.get("score") or 0)
            except (TypeError, ValueError): sc = 0.0
            if not (r.get("match") or match_words(query, nm) or sc >= 70): continue
            tp = ", ".join(t.get("name", "") for t in (r.get("type") or []) if isinstance(t, dict)) or "nodo"
            out.append({"name": nm, "type": "unknown", "description": "ICIJ Offshore Leaks · %s · coincidencia %.0f" % (tp, sc),
                        "url": r.get("id") if isinstance(r.get("id"), str) and safe_url(r.get("id")) else "https://offshoreleaks.icij.org/",
                        "title": "ICIJ Offshore Leaks · " + tp, "snippet": "Aparece en las filtraciones offshore del ICIJ (" + tp + ")."})
        return out[:limit]

@register_source
class InsightCrimeSource(Source):
    slug = "insightcrime"; name = "InSight Crime"; category = MODE_CRIME; categories = (MODE_CRIME, MODE_CYBER); evidence_only = True
    description = "Análisis e investigaciones sobre crimen organizado (InSight Crime)."
    def search(self, query, limit=25):
        raw = http_get("https://insightcrime.org/feed/", params={"s": query}, timeout=15, retries=1)
        return [it for it in parse_feed(raw, "InSight Crime") if match_words(query, it["name"] + " " + it["snippet"])][:limit]

@register_source
class BingNewsSource(Source):
    slug = "bing_news"; name = "Bing Noticias"; category = MODE_CRIME; categories = (MODE_CRIME, MODE_CYBER); evidence_only = True
    description = "Noticias recientes (Bing News RSS)."
    def search(self, query, limit=25):
        raw = http_get("https://www.bing.com/news/search", params={"q": '"' + query + '"', "format": "rss"}, timeout=15, retries=1)
        return [it for it in parse_feed(raw, "Bing Noticias") if match_words(query, it["name"] + " " + it["snippet"])][:limit]

@register_source
class GithubSearchSource(Source):
    slug = "github"; name = "GitHub (repositorios)"; category = MODE_CYBER; categories = (MODE_CRIME, MODE_CYBER); evidence_only = True
    description = "Repositorios públicos: herramientas, listas de IOCs, filtraciones y análisis."
    def search(self, query, limit=25):
        raw = http_get("https://api.github.com/search/repositories", params={"q": query, "per_page": 15, "sort": "stars"},
                       headers={"Accept": "application/vnd.github+json", "User-Agent": "OsintCrime-OSINT"}, timeout=15, retries=1)
        out = []
        for it in (json.loads(raw).get("items") or []):
            fn, desc = it.get("full_name") or "", it.get("description") or ""
            if not fn or not match_words(query, fn + " " + desc): continue
            out.append({"name": fn, "type": "unknown", "description": desc[:300], "url": it.get("html_url") or "",
                        "title": "GitHub · ★%s · %s" % (it.get("stargazers_count") or 0, (it.get("pushed_at") or "")[:10]), "snippet": desc[:300]})
        return out[:limit]

def _safe_search(slug, query, limit):
    src = SOURCES.get(slug)
    if not src or not src.enabled: return slug, [], 0.0, None
    dd = _SRC_DEAD.get(slug)
    if dd and dd[0] > time.time(): return slug, [], 0.0, None          # URL retirada: se salta 24 h (aviso discreto)
    t0 = time.time()
    try:
        res = src.search(query, limit)
        return slug, res, time.time() - t0, None
    except Exception as e:
        msg = str(e)
        if _is_dead_err(msg): _SRC_DEAD[slug] = (time.time() + _SRC_DEAD_TTL, msg[:160])
        return slug, [], time.time() - t0, msg

def _dict_expand_queries(query: str, base_variants: list) -> list:
    out = list(base_variants)
    try:
        for v in cracker_dict_expand(query):
            if v not in out:
                out.append(v)
    except Exception:
        pass
    return out

SEARCH_DEADLINE = float(os.environ.get("OSINT_SEARCH_DEADLINE", "35") or 35)

def _iter_done(futures, deadline):
    """as_completed con tiempo límite global: al vencer, deja de esperar (las fuentes lentas se anotan como sin respuesta)."""
    import concurrent.futures as _cf
    try:
        for fut in as_completed(futures, timeout=deadline): yield fut
    except _cf.TimeoutError:
        return

def search_all(query, per_source=20, category=MODE_CRIME, on_progress=None, errors=None, deep=False):
    src_slugs = [s for s, o in SOURCES.items() if o.enabled and o.applies(category)]
    raw = []
    seen_keys = set()
    variants = _dict_expand_queries(query, query_variants(query, deep))
    if not variants: return raw
    primary = variants[0]
    stats: dict = {}
    ex = ThreadPoolExecutor(max_workers=MAX_WORKERS)
    try:
        futures = {}
        for s in src_slugs:
            vs = [primary] if SOURCES[s].full_scan else variants
            for v in vs:
                futures[ex.submit(_safe_search, s, v, per_source)] = (s, v)
        for fut in _iter_done(futures, SEARCH_DEADLINE):
            s, v = futures[fut]
            try: slug, res, dt, err = fut.result()
            except Exception as e: slug, res, dt, err = s, [], 0.0, str(e)
            st = stats.setdefault(slug, {"ok": 0, "err": None})
            if err: st["err"] = err
            else: st["ok"] += 1
            if on_progress:
                try: on_progress(slug, len(res), dt, err)
                except Exception: pass
            for r in res:
                key = (r.get("url") or r.get("name") or "").lower()
                if key in seen_keys: continue
                seen_keys.add(key)
                r["source"] = slug
                try:
                    blob = " ".join(filter(None, [r.get("name"), r.get("description"), r.get("snippet")]))
                    r["dict_score"] = cracker_dict_score(blob)
                except Exception:
                    r["dict_score"] = 0
                raw.append(r)
        for fut, (s, v) in futures.items():           # lo que no respondió a tiempo: se anota y no se espera
            if not fut.done():
                fut.add_done_callback(lambda f, q_=v, c_=category: _late_store(f, q_, c_))
                fut.cancel()
                st = stats.setdefault(s, {"ok": 0, "err": None})
                st["err"] = st["err"] or ("sin respuesta en %d s (no se espera más)" % SEARCH_DEADLINE)
    finally:
        ex.shutdown(wait=False, cancel_futures=True)
    if errors is not None:
        for slug, st in stats.items():
            if st["err"] and (st["ok"] == 0 or _is_dead_err(st["err"])): errors.append((slug, st["err"]))
    raw.sort(key=lambda r: r.get("dict_score", 0), reverse=True)
    return raw

def persist_results(raw, query, category=MODE_CRIME, save_hits=True):
    """
    Fuentes 'evidence_only' → evidencia de la entidad consultada.
    Resto → entidades propias con su evidencia.
    v1.10.0: guarda snapshot de entidades en `search_hits` para memoria.
    """
    c = db_connect(); ids = set(); qent = None
    votes = Counter()
    try:
        for r in raw:
            src = SOURCES.get(r.get("source"))
            ev_only = bool(src and src.evidence_only)
            country = r.get("country") or infer_country(r.get("snippet") or "", r.get("description") or "")
            if country: votes[country] += 1
            if ev_only:
                if qent is None:
                    qent = get_or_create_entity(c, " ".join(query.split()), "unknown", category=category)
                    if qent: ids.add(qent)
                add_evidence(c, qent, r.get("source", "?"), r.get("url"), r.get("title"),
                             r.get("snippet") or r.get("description"), category=category)
                continue
            eid = get_or_create_entity(c, r.get("name") or "", r.get("type") or "unknown",
                description=r.get("description"), qid=r.get("qid"), country=country,
                aliases=r.get("aliases"), category=category)
            if not eid: continue
            add_evidence(c, eid, r.get("source", "?"), r.get("url"), r.get("title"),
                         r.get("snippet") or r.get("description"), category=category)
            sanc = r.get("sanction")
            if sanc:
                add_sanction(c, eid, sanc.get("list"), sanc.get("program"), r.get("url"), sanc.get("date"))
            ids.add(eid)
        if qent and votes:
            top, n = votes.most_common(1)[0]
            if n >= 3 and n / sum(votes.values()) >= 0.5:
                c.execute("UPDATE entities SET country=COALESCE(country, ?) WHERE id=?", (top, qent))
        search_id = log_search(c, query, len(ids), category=category)
        # Snapshot de la memoria: solo entidades (no evidencias) para reproducir la búsqueda.
        if save_hits:
            rows = [dict(r) for r in c.execute(f"""
                SELECT e.*,
                       (SELECT COUNT(DISTINCT source) FROM evidence WHERE entity_id=e.id) AS n_sources,
                       (SELECT COUNT(*) FROM evidence WHERE entity_id=e.id) AS n_evidence,
                       (SELECT COUNT(*) FROM sanctions WHERE entity_id=e.id) AS n_sanctions
                FROM entities e WHERE e.id IN ({",".join("?" * len(ids)) if ids else "NULL"})
                ORDER BY n_sources DESC, n_evidence DESC
            """, tuple(ids)).fetchall()] if ids else []
            # Añade dict_score si lo traía la raw (buscando por nombre)
            score_by_name = {norm_name(r.get("name") or ""): int(r.get("dict_score") or 0) for r in raw}
            for r in rows:
                r["dict_score"] = score_by_name.get(norm_name(r.get("name") or ""), 0)
            save_search_hits(c, search_id, rows)
        c.commit()
    finally: c.close()
    return ids

def aggregate_entities(ids):
    if not ids: return []
    c = db_connect()
    try:
        qmarks = ",".join("?" * len(ids))
        rows = c.execute(f"""
            SELECT e.*,
                   (SELECT COUNT(DISTINCT source) FROM evidence WHERE entity_id=e.id) AS n_sources,
                   (SELECT COUNT(*) FROM evidence WHERE entity_id=e.id) AS n_evidence,
                   (SELECT COUNT(*) FROM sanctions WHERE entity_id=e.id) AS n_sanctions
            FROM entities e WHERE e.id IN ({qmarks})
            ORDER BY n_sources DESC, n_evidence DESC
        """, tuple(ids)).fetchall()
        return [dict(r) for r in rows]
    finally: c.close()

def do_search(query, per_source=20, category=MODE_CRIME, on_progress=None, errors=None):
    raw = search_all(query, per_source=per_source, category=category,
                     on_progress=on_progress, errors=errors)
    ids = persist_results(raw, query, category=category)
    return aggregate_entities(ids)

def get_entity(eid):
    c = db_connect()
    try:
        e = c.execute("SELECT * FROM entities WHERE id=?", (eid,)).fetchone()
        if not e: return None
        ev = c.execute("""SELECT source, url, title, snippet, seen_at, category FROM evidence
                          WHERE entity_id=? ORDER BY source, seen_at DESC""", (eid,)).fetchall()
        sanc = c.execute("SELECT * FROM sanctions WHERE entity_id=?", (eid,)).fetchall()
        al = c.execute("SELECT alias, source FROM aliases WHERE entity_id=?", (eid,)).fetchall()
        cooc = c.execute("""
            SELECT e2.id, e2.name, e2.type, COUNT(*) AS n
            FROM evidence v1 JOIN evidence v2 ON v1.url = v2.url AND v2.entity_id != v1.entity_id
            JOIN entities e2 ON e2.id = v2.entity_id
            WHERE v1.entity_id = ? AND v1.url != '' GROUP BY e2.id ORDER BY n DESC LIMIT 30
        """, (eid,)).fetchall()
        return {"entity": dict(e), "evidence": [dict(x) for x in ev],
                "sanctions": [dict(x) for x in sanc], "aliases": [dict(x) for x in al],
                "cooccurrence": [dict(x) for x in cooc]}
    finally: c.close()

_COUNTRY_HINTS = {
    "méxico":"Mexico","mexico":"Mexico","sinaloa":"Mexico","colombia":"Colombia","venezuela":"Venezuela","aragua":"Venezuela",
    "brazil":"Brazil","brasil":"Brazil","italy":"Italy","italia":"Italy","ndrangheta":"Italy",
    "spain":"Spain","españa":"Spain","united states":"United States","usa":"United States","estados unidos":"United States",
    "russia":"Russia","rusia":"Russia","russian":"Russia","soviet":"Russia","china":"China","chinese":"China",
    "japan":"Japan","japón":"Japan","yakuza":"Japan","france":"France","francia":"France","germany":"Germany","alemania":"Germany",
    "united kingdom":"United Kingdom","reino unido":"United Kingdom","uk":"United Kingdom","britain":"United Kingdom",
    "netherlands":"Netherlands","países bajos":"Netherlands","turkey":"Turkey","turquía":"Turkey",
    "syria":"Syria","siria":"Syria","iraq":"Iraq","irak":"Iraq","iran":"Iran","irán":"Iran",
    "afghanistan":"Afghanistan","afganistán":"Afghanistan","pakistan":"Pakistan","pakistán":"Pakistan",
    "peru":"Peru","perú":"Peru","chile":"Chile","argentina":"Argentina","guatemala":"Guatemala","honduras":"Honduras",
    "el salvador":"El Salvador","nicaragua":"Nicaragua","costa rica":"Costa Rica","panama":"Panama","panamá":"Panama",
    "cuba":"Cuba","haiti":"Haiti","haití":"Haiti","dominican republic":"Dominican Republic","república dominicana":"Dominican Republic",
    "nigeria":"Nigeria","somalia":"Somalia","libya":"Libya","libia":"Libya","egypt":"Egypt","egipto":"Egypt",
    "lebanon":"Lebanon","líbano":"Lebanon","israel":"Israel","palestine":"Palestine","palestina":"Palestine",
    "saudi arabia":"Saudi Arabia","arabia saudí":"Saudi Arabia","yemen":"Yemen","albania":"Albania","serbia":"Serbia",
    "kosovo":"Kosovo","ukraine":"Ukraine","ucrania":"Ukraine","belarus":"Belarus","bielorrusia":"Belarus",
    "poland":"Poland","polonia":"Poland","portugal":"Portugal","greece":"Greece","grecia":"Greece",
    "india":"India","indonesia":"Indonesia","philippines":"Philippines","filipinas":"Philippines","thailand":"Thailand","tailandia":"Thailand",
    "vietnam":"Vietnam","myanmar":"Myanmar","australia":"Australia","canada":"Canada","canadá":"Canada",
    "morocco":"Morocco","marruecos":"Morocco","algeria":"Algeria","argelia":"Algeria","tunisia":"Tunisia","túnez":"Tunisia",
    "kenya":"Kenya","kenia":"Kenya","south africa":"South Africa","sudáfrica":"South Africa","ethiopia":"Ethiopia","etiopía":"Ethiopia",
    "sudan":"Sudan","sudán":"Sudan","mali":"Mali","malí":"Mali","niger":"Niger","chad":"Chad",
    "switzerland":"Switzerland","suiza":"Switzerland","sweden":"Sweden","suecia":"Sweden","norway":"Norway","noruega":"Norway",
    "denmark":"Denmark","dinamarca":"Denmark","belgium":"Belgium","bélgica":"Belgium","austria":"Austria",
    "ireland":"Ireland","irlanda":"Ireland","new zealand":"New Zealand","nueva zelanda":"New Zealand",
    "taiwan":"Taiwan","taiwán":"Taiwan","south korea":"South Korea","corea del sur":"South Korea",
    "north korea":"North Korea","corea del norte":"North Korea","hong kong":"Hong Kong",
}

_COUNTRY_RE = [(re.compile(r"(?<!\w)" + re.escape(h) + r"(?!\w)"), c) for h, c in _COUNTRY_HINTS.items()]
_COUNTRY_FAST = [(h, rx, c) for (h, _c), (rx, c) in zip(_COUNTRY_HINTS.items(), _COUNTRY_RE)]   # mismo resultado, más rápido

def infer_country(*texts):
    blob = " ".join(t for t in texts if t)
    if not blob: return None
    t = blob.lower()
    best_country = None; best_pos = None
    for rx, country in _COUNTRY_RE:
        m = rx.search(t)
        if m and (best_pos is None or m.start() < best_pos):
            best_pos = m.start(); best_country = country
    return best_country

# ------------------------------------------------------------------------------
# Watchlist
# ------------------------------------------------------------------------------

def _watch_state_path(query, category=MODE_CRIME):
    key = hashlib.md5((category + "|" + query).encode("utf-8")).hexdigest()[:12]
    safe = re.sub(r"[^\w-]", "_", query)[:40] or "query"
    os.makedirs(WATCH_DIR, exist_ok=True)
    return os.path.join(WATCH_DIR, f"{category}_{safe}_{key}.json")

def _watch_load(query, category=MODE_CRIME):
    p = _watch_state_path(query, category)
    if not os.path.exists(p): return {"query": query, "category": category, "seen": [], "last_run": None, "runs": 0}
    try:
        with open(p, "r", encoding="utf-8") as f: return json.load(f)
    except Exception: return {"query": query, "category": category, "seen": [], "last_run": None, "runs": 0}

def _watch_save(query, state, category=MODE_CRIME):
    p = _watch_state_path(query, category)
    with open(p, "w", encoding="utf-8") as f: json.dump(state, f, ensure_ascii=False, indent=2)

def watch_run_once(query, per_source=25, category=MODE_CRIME, quiet=False):
    state = _watch_load(query, category)
    seen_list = list(state.get("seen", []))
    seen_set = set(seen_list)
    errors = []
    raw = search_all(query, per_source=per_source, category=category, errors=errors)
    persist_results(raw, query, category=category)
    new_items = []
    for r in raw:
        key = r.get("url") or f"{r.get('source','?')}|{r.get('name','')}"
        if key and key not in seen_set:
            new_items.append(r); seen_set.add(key); seen_list.append(key)
    state["seen"] = seen_list[-5000:]; state["last_run"] = now_iso()
    state["runs"] = int(state.get("runs", 0)) + 1
    _watch_save(query, state, category)
    if not quiet:
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if new_items:
            cprint(f"\n[{ts}] [{category}] {C.GRN}{len(new_items)} nuevos{C.R} para '{query}'", color=None)
            for r in new_items[:30]:
                cprint(f"  ▸ [{r.get('source','?')}] {(r.get('name') or '')[:80]}", color=C.CYN, bold=True)
        else: cprint(f"[{ts}] [{category}] sin novedades para '{query}'", color=C.D)
        if errors:
            cprint("  ⚠ fuentes con error: " + ", ".join(s for s, _ in errors), color=C.YEL)
    return len(new_items), len(seen_set)

def watch_list():
    if not os.path.isdir(WATCH_DIR): return []
    out = []
    for fn in sorted(os.listdir(WATCH_DIR)):
        if not fn.endswith(".json"): continue
        try:
            with open(os.path.join(WATCH_DIR, fn), "r", encoding="utf-8") as f: out.append(json.load(f))
        except Exception: pass
    return out

# ------------------------------------------------------------------------------
# Dossier y exportes
# ------------------------------------------------------------------------------

def _esc(s): return html.escape(str(s if s is not None else ""))

def _a(url, text=None):
    u = safe_url(url)
    label = html.escape(str(text if text is not None else (url or "")))
    if not u: return label
    return (f'<a href="{html.escape(u, quote=True)}" target="_blank" '
            f'rel="noopener noreferrer nofollow">{label}</a>')

def build_dossier_html(eid):
    r = get_entity(eid)
    if not r: return None
    e = r["entity"]
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    is_cyber = e.get("category") == MODE_CYBER
    cat_label = "Ciberataques" if is_cyber else "Crimen organizado"
    tipo_cls = "cyber" if is_cyber else ("person" if e["type"]=="person" else "org")
    parts = [f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<title>Dossier · {_esc(e['name'])}</title>
<style>body{{font-family:Georgia,serif;max-width:860px;margin:0 auto;padding:2.5rem 2rem 4rem;background:#f7f5ef;color:#1a1f2b;line-height:1.6}}
h1,h2,h3{{font-family:'Helvetica Neue',Arial,sans-serif}}
header{{border-bottom:3px double #1a1f2b;padding-bottom:1rem;margin-bottom:2rem}}
h2{{font-size:1.15rem;margin-top:2rem;border-bottom:1px solid #d6d1c4;color:#0e7490;text-transform:uppercase}}
.tag{{display:inline-block;padding:1px 8px;border-radius:999px;font-size:.72rem;font-weight:600;margin-right:4px;background:#e2e8f0}}
.tag.person{{background:#ede9fe;color:#5b21b6}}.tag.org{{background:#dbeafe;color:#1e40af}}.tag.cyber{{background:#fef3c7;color:#78350f}}
.evidence{{border-left:3px solid #0e7490;padding:.4rem .8rem;margin:.5rem 0;background:#fff;border-radius:0 4px 4px 0;font-size:.88rem}}
.notice{{margin:1rem 0;padding:.6rem .9rem;border:1px solid #d6d1c4;background:#fffbea;font-size:.82rem;border-radius:4px}}
.footer{{margin-top:3rem;padding-top:1rem;border-top:1px solid #d6d1c4;color:#5c6470;font-size:.78rem;text-align:center;font-style:italic}}</style></head><body>
<header><div><b>OSINT CRIMEN + CYBER</b><div style="color:#5c6470">Dossier · {cat_label}</div></div>
<div style="text-align:right;font-size:.8rem;color:#5c6470">ID: {e['id']}<br>Generado: {now}</div></header>
<h1>{_esc(e['name'])} <span class="tag {tipo_cls}">{_esc(e['type'])}</span></h1>
<div class="notice">{_esc(DISCLAIMER)}</div>
"""]
    if e.get("description"): parts.append(f'<p>{_esc(e["description"])}</p>')
    if e.get("country"): parts.append(f'<p>País: {_esc(e["country"])}</p>')
    if r["aliases"]:
        parts.append('<p>Alias: ' + ", ".join(_esc(a["alias"]) for a in r["aliases"][:30]) + '</p>')
    if r["sanctions"]:
        parts.append('<h2>Señalamientos</h2><ul>')
        for s in r["sanctions"][:50]:
            parts.append(f'<li><b>{_esc(s["list_name"])}</b> — {_esc(s["program"])}</li>')
        parts.append('</ul>')
    by_src: dict = {}
    for ev in r["evidence"]: by_src.setdefault(ev["source"], []).append(ev)
    if by_src:
        parts.append(f'<h2>Fuentes ({sum(len(v) for v in by_src.values())})</h2>')
        for src, items in by_src.items():
            parts.append(f'<h3>{_esc(SOURCES.get(src, Source()).name)} · {len(items)}</h3>')
            for ev in items[:80]:
                parts.append('<div class="evidence">')
                if ev.get("title"): parts.append(f'<b>{_esc(truncate(ev["title"],200))}</b><br>')
                if ev.get("snippet"): parts.append(f'{_esc(truncate(ev["snippet"],400))}<br>')
                if safe_url(ev.get("url")): parts.append(_a(ev["url"]))
                parts.append('</div>')
    parts.append(f'<div class="footer">OSINT Crimen + Cyber v{APP_VERSION}</div></body></html>')
    return "".join(parts)

def generate_dossier(eid, out_path):
    out_path = _safe_export_path(out_path)
    doc = build_dossier_html(eid)
    if doc is None:
        cprint(f"  Entidad {eid} no encontrada.", color=C.RED); return False
    with open(out_path, "w", encoding="utf-8") as f: f.write(doc)
    cprint(f"  Dossier guardado en {out_path}", color=C.GRN)
    return True

def export_graphml(path):
    path = _safe_export_path(path)
    c = db_connect()
    ents = c.execute("SELECT id, name, type, country, category FROM entities").fetchall()
    edges = c.execute("""SELECT v1.entity_id AS source, v2.entity_id AS target, COUNT(*) AS weight
        FROM evidence v1 JOIN evidence v2 ON v1.url = v2.url AND v1.entity_id < v2.entity_id
        WHERE v1.url != '' GROUP BY v1.entity_id, v2.entity_id HAVING COUNT(*) >= 1 ORDER BY weight DESC LIMIT 5000""").fetchall()
    c.close()
    out = ['<?xml version="1.0" encoding="UTF-8"?>','<graphml xmlns="http://graphml.graphdrawing.org/xmlns">',
           '  <key id="name" for="node" attr.name="name" attr.type="string"/>',
           '  <key id="type" for="node" attr.name="type" attr.type="string"/>',
           '  <key id="country" for="node" attr.name="country" attr.type="string"/>',
           '  <key id="category" for="node" attr.name="category" attr.type="string"/>',
           '  <key id="weight" for="edge" attr.name="weight" attr.type="int"/>',
           '  <graph id="G" edgedefault="undirected">']
    for e in ents:
        out.append(f'    <node id="n{e["id"]}">')
        out.append(f'      <data key="name">{xml_escape(e["name"] or "")}</data>')
        out.append(f'      <data key="type">{xml_escape(e["type"] or "")}</data>')
        out.append(f'      <data key="country">{xml_escape(e["country"] or "")}</data>')
        out.append(f'      <data key="category">{xml_escape(e["category"] or "crime")}</data>')
        out.append('    </node>')
    for ed in edges:
        out.append(f'    <edge source="n{ed["source"]}" target="n{ed["target"]}">')
        out.append(f'      <data key="weight">{ed["weight"]}</data></edge>')
    out.append('  </graph></graphml>')
    with open(path, "w", encoding="utf-8") as f: f.write("\n".join(out))
    cprint(f"  GraphML exportado a {path}", color=C.GRN)

def export_json(path):
    path = _safe_export_path(path)
    c = db_connect()
    data = {"app": APP_NAME, "version": APP_VERSION, "exported_at": now_iso(),
        "disclaimer": DISCLAIMER,
        "entities": [dict(r) for r in c.execute("SELECT * FROM entities")],
        "evidence": [dict(r) for r in c.execute("SELECT * FROM evidence")],
        "sanctions": [dict(r) for r in c.execute("SELECT * FROM sanctions")],
        "aliases": [dict(r) for r in c.execute("SELECT * FROM aliases")],
        "searches": [dict(r) for r in c.execute("SELECT * FROM searches")],
        "search_hits": [dict(r) for r in c.execute("SELECT * FROM search_hits")]}
    c.close()
    with open(path, "w", encoding="utf-8") as f: json.dump(data, f, ensure_ascii=False, indent=2)
    cprint(f"  Exportado a {path}", color=C.GRN)

# ------------------------------------------------------------------------------
# Salida en terminal
# ------------------------------------------------------------------------------

def print_search_results(rows, errors=None):
    if errors:
        for slug, msg in errors:
            cprint(f"  ⚠ {SOURCES.get(slug, Source()).name}: {truncate(msg, 110)}", color=C.YEL)
    if not rows: cprint("  Sin resultados.", color=C.YEL); return
    annotate_cyber_kinds(rows)
    print(); cprint(f"  {len(rows)} entidades.", color=C.D)
    _kc = Counter(r.get("kind") for r in rows if r.get("kind"))
    if _kc: print_kind_legend(_kc)
    print()
    for r in rows:
        cat = r.get("category","crime")
        cc = C.YEL if cat == MODE_CYBER else C.BLU
        tipo = r["type"].upper()
        tc = C.MAG if tipo == "PERSON" else C.BLU if tipo == "ORG" else C.D
        cprint(f"  [{r['id']:>5}] ", color=C.GRN, bold=True, end="")
        cprint(f"[{cat}] ", color=cc, end="")
        kind_cprint(r.get("kind"))
        cprint(f"{r['name']}", color=C.WHT, bold=True, end=" ")
        cprint(f"({tipo})", color=tc, end=" ")
        extra = f" · {r['n_sanctions']} señalamientos" if r.get("n_sanctions") else ""
        cprint(f"· {r['n_sources']} fuentes · {r['n_evidence']} evidencias{extra}", color=C.D)
        if r.get("description"): cprint(f"          {truncate(r['description'], 130)}", color=C.D)
        if r.get("country"): cprint(f"          País: {r['country']}", color=C.D)

def print_entity_report(eid):
    r = get_entity(eid)
    if not r: cprint("  No encontrado.", color=C.RED); return
    e = r["entity"]; cat = e.get("category","crime")
    cc = C.YEL if cat == MODE_CYBER else C.BLU
    print(); hr("═")
    cprint(f"  [{cat}] ", color=cc, bold=True, end="")
    if cat == MODE_CYBER:
        kind_cprint(classify_cyber(e["name"], e.get("description"), {ev["source"] for ev in r["evidence"]}))
    cprint(f"{e['name']}", color=C.WHT, bold=True, end="  ")
    cprint(f"[{e['type'].upper()}]", color=C.MAG if e["type"]=="person" else C.BLU)
    hr("═")
    cprint(textwrap.fill("  ⚠ " + DISCLAIMER, 76, subsequent_indent="    "), color=C.YEL)
    if e.get("description"): print(textwrap.fill("  " + e["description"], 76, subsequent_indent="  "))
    if e.get("country"): cprint(f"  País: {e['country']}", color=C.D)
    if r["sanctions"]:
        print(); cprint("  ── SEÑALAMIENTOS", color=C.RED, bold=True)
        for s in r["sanctions"][:20]:
            cprint(f"    · {s['list_name']} — {truncate(s['program'] or '', 90)}", color=C.WHT)
    by_src: dict = {}
    for ev in r["evidence"]: by_src.setdefault(ev["source"], []).append(ev)
    if by_src:
        print(); cprint("  ── FUENTES", color=C.YEL, bold=True)
        for src, items in by_src.items():
            cprint(f"\n  ▸ {SOURCES.get(src, Source()).name} ({len(items)})", color=C.CYN, bold=True)
            for ev in items[:15]:
                cprint(f"    · {truncate(ev['title'] or '', 100)}", color=C.D)
                if safe_url(ev.get("url")): cprint(f"      {ellipsize_mid(ev['url'], 76)}", color=C.BLU)
    print()

# ------------------------------------------------------------------------------
# MEMORIA — reabrir una búsqueda antigua desde la base de datos
# ------------------------------------------------------------------------------

def print_history_detail(search_id):
    """Muestra una búsqueda antigua y sus entidades (desde la BD)."""
    h = history_get(search_id)
    if not h:
        cprint("  Búsqueda no encontrada.", color=C.RED); return
    s = h["search"]; hits = h["hits"]
    cc = C.YEL if s.get("category") == MODE_CYBER else C.BLU
    print(); hr("═")
    cprint("  MEMORIA · búsqueda #", color=C.CYN, bold=True, end="")
    cprint(f"{s['id']}", color=C.GRN, bold=True, end="  ")
    cprint(f"[{s.get('category','crime')}]", color=cc, bold=True)
    hr("═")
    cprint(f"  Consulta : {s['query']}", color=C.WHT, bold=True)
    cprint(f"  Fecha    : {s['ran_at'][:19]}  ({relative_time(s['ran_at'])})", color=C.D)
    cprint(f"  Resultado: {s['n_results']} entidades · snapshot con {len(hits)} hits", color=C.D)
    if not hits:
        cprint("\n  (Sin snapshot guardado: búsqueda anterior a v1.10.0)", color=C.YEL)
        input_prompt("\n  Enter…"); return
    annotate_cyber_kinds([x["entity"] for x in hits])
    print(); cprint("  Entidades:", color=C.YEL, bold=True)
    for h_ in hits:
        e = h_["entity"]
        tipo = (e.get("type") or "unknown").upper()
        tc = C.MAG if tipo == "PERSON" else C.BLU if tipo == "ORG" else C.D
        cat = e.get("category") or s.get("category") or "crime"
        cc2 = C.YEL if cat == MODE_CYBER else C.BLU
        flag = "" if h_.get("current") else f" {C.YEL}(snapshot){C.R}"
        cprint(f"  [{e['id']:>5}] ", color=C.GRN, bold=True, end="")
        cprint(f"[{cat}] ", color=cc2, end="")
        kind_cprint(e.get("kind"))
        cprint(f"{e.get('name','?')}", color=C.WHT, bold=True, end=" ")
        cprint(f"({tipo})", color=tc, end=" ")
        cprint(f"· {h_.get('n_sources',0)} fuentes · {h_.get('n_evidence',0)} evidencias{flag}", color=C.D)
    print()
    sel = input_prompt("  Ver entidad por ID (Enter = volver) > ")
    if sel.isdigit(): print_entity_report(int(sel)); input_prompt("  Enter…")

def print_history_summary(limit=40, mode=None, query=None):
    rows = history_list(query=query, mode=mode, limit=limit)
    if not rows:
        cprint("  Sin búsquedas registradas.", color=C.YEL); return
    for r in rows:
        cc = C.YEL if r["category"] == MODE_CYBER else C.BLU
        # cuenta hits guardados
        c = db_connect()
        try:
            n_hits = c.execute("SELECT COUNT(*) FROM search_hits WHERE search_id=?", (r["id"],)).fetchone()[0]
        finally:
            c.close()
        cprint(f"  [{r['id']:>5}] ", color=C.GRN, bold=True, end="")
        cprint(f"[{r['category']}] ", color=cc, end="")
        cprint(f"{r['ran_at'][:19]}  ", color=C.D, end="")
        cprint(f"{r['n_results']:>4} · ", color=C.D, end="")
        cprint(f"{r['query']}", color=C.WHT, end="")
        if n_hits: cprint(f"  ({n_hits} hits en memoria)", color=C.D)
        else: print()

# ------------------------------------------------------------------------------
# Menús
# ------------------------------------------------------------------------------

MENU_ITEMS = [
    ("1","Buscar"),("2","Ver ficha por ID"),("3","Historial / memoria"),("4","Fuentes y estado"),
    ("5","Activar/desactivar fuentes"),("6","Abrir panel web"),("7","Datos · OpenSanctions"),
    ("8","Datos · ONU"),("9","Datos · OFAC"),("w","Watchlist"),("d","Generar dossier"),
    ("g","Exportar grafo GraphML"),("e","Exportar base a JSON"),("s","Estadísticas"),
    ("m","Cambiar modo (crime/cyber)"),("c","Diccionario crackers"),("t","Telegram pasivo / historia"),("0","Salir"),
]
CURRENT_MODE = [MODE_CRIME]

def draw_menu():
    hr("═"); mode = CURRENT_MODE[0]
    mc = C.YEL if mode == MODE_CYBER else C.BLU
    cprint(f"  MENÚ · {APP_NAME} v{APP_VERSION} · MODO: ", color=C.CYN, bold=True, end="")
    cprint(mode.upper(), color=mc, bold=True); hr("═")
    for i in range(0, len(MENU_ITEMS), 2):
        row = MENU_ITEMS[i:i+2]; line = ""
        for key, label in row: line += f"  {C.GRN}{key:>2}{C.R}  {label:<32}"
        print(line)
    hr("─"); cprint("  Escribe número/letra y pulsa Enter.", color=C.D)

def input_prompt(label="  ➤ "):
    try: return input(f"{C.B}{C.CYN}{label}{C.R}").strip()
    except (EOFError, KeyboardInterrupt): return "0"

def menu_loop():
    db_init()
    while True:
        banner(); draw_menu()
        opt = input_prompt().lower()
        if opt == "0": print(); cprint("  Hasta luego.", color=C.CYN); return
        try:
            if opt == "1": menu_buscar()
            elif opt == "2": menu_ver_ficha()
            elif opt == "3": menu_historial()
            elif opt == "4": menu_fuentes()
            elif opt == "5": menu_toggle_fuentes()
            elif opt == "6": menu_web()
            elif opt == "7": menu_opensanctions()
            elif opt == "8": menu_update_un()
            elif opt == "9": menu_update_ofac()
            elif opt == "w": menu_watch()
            elif opt == "d": menu_dossier()
            elif opt == "g": menu_graphml()
            elif opt == "e": menu_export()
            elif opt == "s": menu_stats()
            elif opt == "c": menu_cracker_dict()
            elif opt == "t": menu_telegram()
            elif opt == "m":
                CURRENT_MODE[0] = MODE_CYBER if CURRENT_MODE[0] == MODE_CRIME else MODE_CRIME
                cprint(f"  Modo: {CURRENT_MODE[0].upper()}", color=C.GRN); time.sleep(0.8)
            else: cprint("  Opción no válida.", color=C.RED); time.sleep(0.8)
        except KeyboardInterrupt: print(); continue
        except Exception as e:
            cprint(f"\n  Error: {e}", color=C.RED); traceback.print_exc(); input_prompt("  Enter…")

def menu_buscar():
    banner(); hr("═"); mode = CURRENT_MODE[0]
    mc = C.YEL if mode == MODE_CYBER else C.BLU
    cprint("  BÚSQUEDA · MODO: ", color=C.CYN, bold=True, end=""); cprint(mode.upper(), color=mc, bold=True); hr("═")
    q = input_prompt("  Consulta > ")
    if not q: return
    activas = [s for s, obj in SOURCES.items() if obj.enabled and obj.applies(mode)]
    cprint(f"  Consultando {len(activas)} fuentes…\n", color=C.D)
    try:
        extras = cracker_dict_expand(q)
        if extras:
            cprint(f"  Diccionario: +{len(extras)} variantes para '{q}'", color=C.CYN)
    except Exception: pass
    print(); lock = Lock()
    def on_prog(slug, n, dt, err):
        with lock:
            name = SOURCES.get(slug, Source()).name
            st = f"{C.RED}error{C.R}" if err else f"{C.GRN}{n}{C.R}"
            tail = f"  {C.RED}{truncate(err, 50)}{C.R}" if err else ""
            cprint(f"    {name:<24} {st:>10} ({dt:.1f}s){tail}", color=C.D)
    errors = []
    try: rows = do_search(q, per_source=20, category=mode, on_progress=on_prog, errors=errors)
    except Exception as e:
        cprint(f"  Error: {e}", color=C.RED); input_prompt("  Enter…"); return
    print(); print_search_results(rows, errors); print()
    sel = input_prompt("  ID > ")
    if sel.isdigit(): print_entity_report(int(sel)); input_prompt("  Enter…")

def menu_ver_ficha():
    banner(); hr("═"); cprint("  FICHA POR ID", color=C.CYN, bold=True); hr("═")
    sel = input_prompt("  ID > ")
    if sel.isdigit(): print_entity_report(int(sel))
    input_prompt("  Enter…")

def menu_historial():
    """Submenú del historial / memoria (v1.10.0)."""
    while True:
        banner(); hr("═"); cprint("  HISTORIAL / MEMORIA", color=C.CYN, bold=True); hr("═")
        cprint("  1) Ver últimas búsquedas", color=C.WHT)
        cprint("  2) Buscar en el historial", color=C.WHT)
        cprint("  3) Ver detalle de una búsqueda", color=C.WHT)
        cprint("  4) Reabrir en vivo (vuelve a consultar fuentes)", color=C.WHT)
        cprint("  5) Borrar historial", color=C.WHT)
        cprint("  6) Exportar historial a JSON", color=C.WHT)
        cprint("  0) Volver", color=C.D)
        sel = input_prompt("  > ")
        if sel == "0": return
        try:
            if sel == "1":
                banner(); hr("═"); cprint("  ÚLTIMAS BÚSQUEDAS", color=C.CYN, bold=True); hr("═")
                print_history_summary(limit=40)
                input_prompt("\n  Enter…")
            elif sel == "2":
                banner(); hr("═"); cprint("  BUSCAR EN HISTORIAL", color=C.CYN, bold=True); hr("═")
                q = input_prompt("  Texto a buscar (substring) > ")
                cc = input_prompt(f"  Modo [crime/cyber/ambos] ({CURRENT_MODE[0]}) > ").lower()
                m = cc if cc in (MODE_CRIME, MODE_CYBER) else None
                n = history_count(query=q or None, mode=m)
                cprint(f"  {n} coincidencias.", color=C.GRN)
                print_history_summary(limit=80, mode=m, query=q or None)
                input_prompt("\n  Enter…")
            elif sel == "3":
                banner(); hr("═"); cprint("  DETALLE DE BÚSQUEDA", color=C.CYN, bold=True); hr("═")
                sid = input_prompt("  ID de búsqueda > ")
                if sid.isdigit(): print_history_detail(int(sid))
            elif sel == "4":
                banner(); hr("═"); cprint("  REABRIR EN VIVO", color=C.CYN, bold=True); hr("═")
                sid = input_prompt("  ID de búsqueda > ")
                if not sid.isdigit(): continue
                h = history_get(int(sid))
                if not h: cprint("  No encontrada.", color=C.RED); input_prompt("  Enter…"); continue
                s = h["search"]
                cprint(f"  Reejecutando '{s['query']}' en modo {s['category']}…", color=C.D)
                errors = []
                try:
                    rows = do_search(s["query"], per_source=20, category=s["category"], errors=errors)
                except Exception as e:
                    cprint(f"  Error: {e}", color=C.RED); input_prompt("  Enter…"); continue
                print_search_results(rows, errors)
                input_prompt("\n  Enter…")
            elif sel == "5":
                banner(); hr("═"); cprint("  BORRAR HISTORIAL", color=C.CYN, bold=True); hr("═")
                cprint("  1) Borrar una búsqueda por ID", color=C.WHT)
                cprint("  2) Borrar todo el historial de un modo", color=C.WHT)
                cprint("  3) Borrar búsquedas más antiguas de N días", color=C.WHT)
                sub = input_prompt("  > ")
                if sub == "1":
                    sid = input_prompt("  ID > ")
                    if sid.isdigit():
                        n = history_delete(search_id=int(sid))
                        cprint(f"  Borradas {n} filas.", color=C.GRN)
                elif sub == "2":
                    cc = input_prompt("  Modo [crime/cyber] > ").lower()
                    if cc in (MODE_CRIME, MODE_CYBER):
                        n = history_delete(mode=cc)
                        cprint(f"  Borradas {n} búsquedas.", color=C.GRN)
                elif sub == "3":
                    d = input_prompt("  Días > ")
                    if d.isdigit():
                        n = history_delete(older_than_days=int(d))
                        cprint(f"  Borradas {n} búsquedas.", color=C.GRN)
                input_prompt("  Enter…")
            elif sel == "6":
                banner(); hr("═"); cprint("  EXPORTAR HISTORIAL", color=C.CYN, bold=True); hr("═")
                path = input_prompt("  Ruta [historial.json] > ") or "historial.json"
                try:
                    history_export_json(path)
                    cprint(f"  Exportado a {path}", color=C.GRN)
                except ValueError as e:
                    cprint(f"  {e}", color=C.RED)
                input_prompt("  Enter…")
        except KeyboardInterrupt:
            print(); continue
        except Exception as e:
            cprint(f"  Error: {e}", color=C.RED); traceback.print_exc(); input_prompt("  Enter…")

def menu_fuentes():
    banner(); hr("═"); cprint("  FUENTES", color=C.CYN, bold=True); hr("═")
    for s, obj in SOURCES.items():
        mark = f"{C.GRN}[ON]{C.R}" if obj.enabled else f"{C.RED}[off]{C.R}"
        cc = C.YEL if obj.category == MODE_CYBER else C.BLU
        arc = f" {C.YEL}[ARCHIVADA]{C.R}" if getattr(obj, "archived", False) else ""
        cprint(f"  {mark} ", end="")
        cprint(f"[{obj.category}] ", color=cc, end="")
        cprint(f"{obj.name:<24} {obj.description}{arc}", color=C.WHT)
    input_prompt("\n  Enter…")

def menu_toggle_fuentes():
    banner(); hr("═"); cprint("  ACTIVAR/DESACTIVAR FUENTES", color=C.CYN, bold=True); hr("═")
    keys = list(SOURCES.keys())
    for i, k in enumerate(keys, 1):
        obj = SOURCES[k]
        mark = f"{C.GRN}ON {C.R}" if obj.enabled else f"{C.RED}off{C.R}"
        arc = f" {C.YEL}[ARCHIVADA]{C.R}" if getattr(obj, "archived", False) else ""
        cprint(f"  {i:>2}) {mark} [{obj.category}] {obj.name}{arc}")
    print(); cprint("  Números separados por coma, o Enter…", color=C.D)
    sel = input_prompt("  > ")
    if not sel: return
    for part in sel.split(","):
        part = part.strip()
        if part.isdigit():
            i = int(part) - 1
            if 0 <= i < len(keys): SOURCES[keys[i]].enabled = not SOURCES[keys[i]].enabled

def menu_cracker_dict():
    banner(); hr("═"); cprint("  DICCIONARIO DE CRACKERS / GRUPOS CYBER", color=C.CYN, bold=True); hr("═")
    st = cracker_dict_stats()
    cprint(f"  Ruta configurada : {st['path']}", color=C.D)
    cprint(f"  Cargado desde    : {st['loaded_from']}", color=C.D)
    cprint(f"  Nombres únicos   : {st['names']}", color=C.GRN)
    cprint(f"  Entradas lookup  : {st['entries']}", color=C.GRN)
    print()
    cprint("  Prueba de expansión (escribe un nombre, Enter para salir):", color=C.WHT)
    while True:
        q = input_prompt("  Nombre > ")
        if not q: break
        ex = cracker_dict_expand(q)
        sc = cracker_dict_score(q)
        cprint(f"  Variantes ({len(ex)}): " + ", ".join(ex[:15]) if ex else "  Sin variantes.", color=C.CYN)
        cprint(f"  Score del propio texto: {sc}", color=C.D)
    input_prompt("  Enter…")

def menu_watch():
    banner(); hr("═"); cprint("  WATCHLIST", color=C.CYN, bold=True); hr("═")
    cprint("  1) Ejecutar una vez", color=C.WHT); cprint("  2) Bucle", color=C.WHT)
    cprint("  3) Ver watchlists", color=C.WHT); cprint("  0) Volver", color=C.D)
    sel = input_prompt("  > "); mode = CURRENT_MODE[0]
    if sel == "1":
        q = input_prompt("  Consulta > ")
        if q: watch_run_once(q, category=mode)
        input_prompt("  Enter…")
    elif sel == "2":
        q = input_prompt("  Consulta > ")
        if not q: return
        try: interval = int(input_prompt("  Intervalo s [3600] > ") or "3600")
        except ValueError: interval = 3600
        try:
            while True:
                watch_run_once(q, category=mode)
                cprint(f"  ⏳ próxima en {interval} s", color=C.D); time.sleep(interval)
        except KeyboardInterrupt: cprint("\n  detenida.", color=C.YEL)
        input_prompt("  Enter…")
    elif sel == "3":
        for s in watch_list():
            cc = C.YEL if s.get("category") == MODE_CYBER else C.BLU
            cprint(f"  · ", end=""); cprint(f"[{s.get('category','crime')}] ", color=cc, end="")
            cprint(f"{s.get('query','?')} ({len(s.get('seen',[]))} vistos)")
        input_prompt("\n  Enter…")

def menu_dossier():
    banner(); hr("═"); cprint("  DOSSIER HTML", color=C.CYN, bold=True); hr("═")
    eid_s = input_prompt("  ID > ")
    if not eid_s.isdigit(): return
    eid = int(eid_s); path = input_prompt(f"  Ruta [dossier_{eid}.html] > ") or f"dossier_{eid}.html"
    try: generate_dossier(eid, path)
    except ValueError as e: cprint(f"  {e}", color=C.RED)
    input_prompt("  Enter…")

def menu_graphml():
    banner(); hr("═"); cprint("  EXPORTAR GRAPHML", color=C.CYN, bold=True); hr("═")
    path = input_prompt("  Ruta [grafo.graphml] > ") or "grafo.graphml"
    try: export_graphml(path)
    except ValueError as e: cprint(f"  {e}", color=C.RED)
    input_prompt("  Enter…")

def menu_web():
    banner(); hr("═"); cprint("  PANEL WEB", color=C.CYN, bold=True); hr("═")
    host = input_prompt("  Host [127.0.0.1] > ") or "127.0.0.1"
    port_s = input_prompt("  Puerto [8765] > ") or "8765"
    try: port = int(port_s)
    except ValueError: return
    if _remote_web_blocked(host):
        input_prompt("  Enter…"); return
    try: run_web(host, port, open_browser=True)
    except KeyboardInterrupt: cprint("\n  Panel detenido.", color=C.YEL); input_prompt("  Enter…")

def menu_opensanctions():
    banner(); hr("═"); cprint("  OPEN SANCTIONS", color=C.CYN, bold=True); hr("═")
    if input_prompt("  ¿Continuar? [s/N] > ").lower() == "s": download_opensanctions()
    input_prompt("  Enter…")

def _download_cache(slug, path, timeout):
    raw = http_get(SOURCES[slug].endpoint, raw=True, use_cache=False, timeout=timeout)
    tmp = path + ".part"
    with open(tmp, "wb") as f: f.write(raw)
    os.replace(tmp, path)
    return len(raw)

def menu_update_un():
    banner(); hr("═"); cprint("  ONU", color=C.CYN, bold=True); hr("═")
    try: cprint(f"  OK · {_download_cache('un', UN_CACHE_PATH, 180):,} bytes", color=C.GRN)
    except Exception as e: cprint(f"  Error: {e}", color=C.RED)
    input_prompt("  Enter…")

def menu_update_ofac():
    banner(); hr("═"); cprint("  OFAC", color=C.CYN, bold=True); hr("═")
    try: cprint(f"  OK · {_download_cache('ofac', OFAC_CACHE_PATH, 240):,} bytes", color=C.GRN)
    except Exception as e: cprint(f"  Error: {e}", color=C.RED)
    input_prompt("  Enter…")

def menu_export():
    banner(); hr("═"); cprint("  EXPORTAR JSON", color=C.CYN, bold=True); hr("═")
    path = input_prompt("  Ruta [osint_dump.json] > ") or "osint_dump.json"
    try: export_json(path)
    except ValueError as e: cprint(f"  {e}", color=C.RED)
    input_prompt("  Enter…")

def menu_stats():
    banner(); hr("═"); cprint("  ESTADÍSTICAS", color=C.CYN, bold=True); hr("═")
    for cat in (MODE_CRIME, MODE_CYBER):
        cc = C.YEL if cat == MODE_CYBER else C.BLU
        cprint(f"\n  [{cat}]", color=cc, bold=True)
        for k, v in db_stats(cat).items(): cprint(f"    {k:<12} {v:>8,}", color=C.WHT)
    print(); c = db_connect()
    tops = c.execute("""SELECT e.id, e.name, e.category,
               (SELECT COUNT(*) FROM evidence WHERE entity_id=e.id) AS n
        FROM entities e ORDER BY n DESC LIMIT 10""").fetchall()
    c.close()
    cprint("  Top 10:", color=C.YEL)
    for r in tops:
        cc = C.YEL if r["category"] == MODE_CYBER else C.BLU
        cprint(f"    [{r['id']:>5}] ", color=C.GRN, end="")
        cprint(f"[{r['category']}] ", color=cc, end="")
        cprint(f"{r['name'][:48]:<50} {r['n']:>5}")
    input_prompt("\n  Enter…")

def download_opensanctions():
    url = "https://data.opensanctions.org/datasets/latest/default/entities.ftm.json"
    cprint(f"  Descargando {url}", color=C.D)
    tmp = OPENSANCTIONS_PATH + ".part"
    n_in = n_out = 0; ok = False
    try:
        with open(tmp, "w", encoding="utf-8") as out:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=300) as r:
                for raw_line in r:
                    n_in += 1
                    try:
                        line_str = raw_line.decode("utf-8") if isinstance(raw_line, bytes) else raw_line
                        ent = json.loads(line_str)
                    except Exception: continue
                    topics = ent.get("properties", {}).get("topics", [])
                    if any(t.startswith("crime") for t in topics): out.write(line_str); n_out += 1
                    if n_in % 25000 == 0: cprint(f"    {n_in:,} / {n_out:,}", color=C.D)
        ok = True
    except Exception as e: cprint(f"  Error: {e}", color=C.RED)
    if ok:
        os.replace(tmp, OPENSANCTIONS_PATH)
        cprint(f"  Listo: {n_out:,} entidades (ya se usa en las búsquedas)", color=C.GRN)
    else:
        try: os.remove(tmp)
        except OSError: pass
        cprint("  Descarga incompleta: se conserva el volcado anterior (si existía).", color=C.YEL)

# ==============================================================================
# PANEL WEB
# ==============================================================================

WEB_CSS = r"""
*{box-sizing:border-box}
html,body{margin:0;padding:0;min-height:100%}
body{background:radial-gradient(1200px 700px at 20% -10%, #0d1b3a 0%, #050b18 55%, #02040a 100%);
  color:#dbe4f0;font-family:'Inter','Segoe UI',system-ui,-apple-system,Roboto,sans-serif;
  line-height:1.55;-webkit-font-smoothing:antialiased;overflow-x:hidden;}
a{color:#67e8f9;text-decoration:none;transition:color .2s}
a:hover{color:#a5f3fc;text-decoration:none}
#bg{position:fixed;inset:0;width:100vw;height:100vh;z-index:-1;display:block;pointer-events:none}
#bg-overlay{position:fixed;inset:0;z-index:-1;pointer-events:none;
  background:radial-gradient(800px 500px at 80% 10%, rgba(168,85,247,0.10), transparent 60%),
    radial-gradient(700px 500px at 15% 90%, rgba(34,211,238,0.10), transparent 60%);}
header{border-bottom:1px solid rgba(103,232,249,0.10);padding:1rem 2rem;
  background:rgba(6,12,24,0.55);backdrop-filter:blur(14px) saturate(150%);
  -webkit-backdrop-filter:blur(14px) saturate(150%);
  display:flex;align-items:center;gap:1rem;position:sticky;top:0;z-index:10;}
header::after{content:'';position:absolute;left:0;right:0;bottom:-1px;height:1px;
  background:linear-gradient(90deg,transparent,#22d3ee,#a78bfa,transparent);opacity:.55;}
header h1{margin:0;font-size:1.2rem;font-weight:700;letter-spacing:.4px;
  background:linear-gradient(90deg,#a5f3fc,#67e8f9 30%,#a78bfa 70%,#c4b5fd);
  -webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(0 0 14px rgba(103,232,249,0.25));}
header .ver{color:#7dd3fc;font-size:.75rem;letter-spacing:.5px;padding:2px 8px;
  border-radius:6px;background:rgba(34,211,238,0.10);border:1px solid rgba(34,211,238,0.2);}
header a.muted{color:#94a3b8}
header a.muted:hover{color:#67e8f9}
main{max-width:1120px;margin:0 auto;padding:2.5rem 1.5rem 4rem;position:relative;}
.mode-switch{display:inline-flex;gap:.3rem;align-items:center;padding:4px 6px;border-radius:10px;
  background:rgba(8,16,32,0.6);border:1px solid rgba(103,232,249,0.20);font-size:.8rem;}
.mode-switch button{background:transparent;border:0;color:#a5b4d0;padding:5px 14px;border-radius:8px;
  cursor:pointer;font-family:inherit;font-weight:700;transition:all .15s;font-size:.8rem;letter-spacing:.4px;}
.mode-switch button:hover{color:#a5f3fc;background:rgba(34,211,238,0.10)}
.mode-switch button.active-crime{background:linear-gradient(135deg,#22d3ee,#3b82f6);color:#04121c;}
.mode-switch button.active-cyber{background:linear-gradient(135deg,#f59e0b,#ef4444);color:#1a0d00;}
.searchbar{display:flex;gap:.6rem;margin:1.2rem 0 2rem;position:relative}
.searchbar input{flex:1;padding:1rem 1.2rem;font-size:1rem;color:#e2e8f0;
  background:rgba(8,16,32,0.55);border:1px solid rgba(103,232,249,0.20);
  border-radius:12px;outline:none;backdrop-filter:blur(10px) saturate(140%);
  -webkit-backdrop-filter:blur(10px) saturate(140%);
  transition:border-color .2s, box-shadow .25s, transform .15s;}
.searchbar input::placeholder{color:#64748b}
.searchbar input:focus{border-color:rgba(103,232,249,0.7);
  box-shadow:0 0 0 3px rgba(34,211,238,0.15), 0 0 40px rgba(34,211,238,0.20);transform:translateY(-1px);}
.searchbar button{padding:1rem 1.6rem;font-size:1rem;font-weight:600;letter-spacing:.3px;color:#04121c;
  background:linear-gradient(135deg,#22d3ee 0%,#67e8f9 45%,#a78bfa 100%);
  border:0;border-radius:12px;cursor:pointer;
  box-shadow:0 6px 24px rgba(34,211,238,0.35), inset 0 1px 0 rgba(255,255,255,0.25);
  transition:transform .12s, box-shadow .25s, filter .2s;}
.searchbar button:hover{transform:translateY(-2px);
  box-shadow:0 10px 32px rgba(34,211,238,0.55), inset 0 1px 0 rgba(255,255,255,0.35);filter:brightness(1.08);}
.card{border:1px solid rgba(103,232,249,0.12);border-radius:14px;padding:1.05rem 1.3rem;
  margin:.75rem 0;background:rgba(9,17,32,0.55);backdrop-filter:blur(12px) saturate(140%);
  -webkit-backdrop-filter:blur(12px) saturate(140%);box-shadow:0 8px 24px rgba(0,0,0,0.35);
  transition:border-color .2s, box-shadow .25s, transform .18s, background .25s;
  position:relative;overflow:hidden;}
.card:hover{border-color:rgba(103,232,249,0.35);transform:translateY(-2px);
  box-shadow:0 14px 40px rgba(34,211,238,0.18), 0 8px 24px rgba(0,0,0,0.45);
  background:rgba(12,22,42,0.65);}
.card.cyber:hover{border-color:rgba(245,158,11,0.45);
  box-shadow:0 14px 40px rgba(245,158,11,0.18), 0 8px 24px rgba(0,0,0,0.45);}
.card.memory{border-color:rgba(52,211,153,0.35);
  background:linear-gradient(135deg, rgba(52,211,153,0.06), rgba(9,17,32,0.55) 50%);}
.card.memory:hover{border-color:rgba(52,211,153,0.65);
  box-shadow:0 14px 40px rgba(52,211,153,0.18), 0 8px 24px rgba(0,0,0,0.45);}
.tag{display:inline-block;padding:2px 10px;border-radius:999px;font-size:.74rem;
  font-weight:600;letter-spacing:.3px;margin-right:6px;border:1px solid transparent;
  background:rgba(148,163,184,0.10);color:#cbd5e1;border-color:rgba(148,163,184,0.22);}
.tag.person{background:rgba(167,139,250,0.15);color:#d8b4fe;border-color:rgba(167,139,250,0.40);}
.tag.org{background:rgba(56,189,248,0.14);color:#7dd3fc;border-color:rgba(56,189,248,0.40);}
.tag.src{background:rgba(52,211,153,0.14);color:#6ee7b7;border-color:rgba(52,211,153,0.40);}
.tag.watch{background:rgba(251,191,36,0.15);color:#fcd34d;border-color:rgba(251,191,36,0.45);}
.tag.crime{background:rgba(59,130,246,0.15);color:#93c5fd;border-color:rgba(59,130,246,0.40);}
.tag.cyber{background:rgba(245,158,11,0.15);color:#fcd34d;border-color:rgba(245,158,11,0.45);}
.tag.sanc{background:rgba(239,68,68,0.15);color:#fca5a5;border-color:rgba(239,68,68,0.45);}
.tag.archived{background:rgba(148,163,184,0.20);color:#e2e8f0;border-color:rgba(148,163,184,0.55);}
.tag.dict{background:rgba(52,211,153,0.18);color:#6ee7b7;border-color:rgba(52,211,153,0.50);}
.tag.memory{background:rgba(52,211,153,0.18);color:#6ee7b7;border-color:rgba(52,211,153,0.55);}
.tag.snapshot{background:rgba(251,146,60,0.15);color:#fdba74;border-color:rgba(251,146,60,0.45);}
.pill{display:inline-block;padding:4px 12px;border-radius:999px;background:rgba(8,16,32,0.6);
  border:1px solid rgba(103,232,249,0.20);font-size:.78rem;color:#a5b4d0;margin:.18rem .2rem 0 0;transition:all .2s;}
.pill:hover{border-color:rgba(103,232,249,0.55);color:#a5f3fc;
  box-shadow:0 0 16px rgba(34,211,238,0.25);transform:translateY(-1px);}
.pill.cyber{border-color:rgba(245,158,11,0.35)}
.pill.cyber:hover{border-color:rgba(245,158,11,0.65);color:#fcd34d;
  box-shadow:0 0 16px rgba(245,158,11,0.25);}
.pill.memory{border-color:rgba(52,211,153,0.45);color:#6ee7b7;}
.pill.memory:hover{border-color:rgba(52,211,153,0.75);color:#a7f3d0;
  box-shadow:0 0 16px rgba(52,211,153,0.30);}
.muted{color:#7d8fa8;font-size:.88rem}
.notice{margin:.9rem 0;padding:.6rem .9rem;border-radius:10px;font-size:.82rem;color:#fcd34d;
  background:rgba(251,191,36,0.07);border:1px solid rgba(251,191,36,0.28);}
.notice.err{color:#fca5a5;background:rgba(239,68,68,0.07);border-color:rgba(239,68,68,0.30);}
.notice.archived{color:#e2e8f0;background:rgba(148,163,184,0.10);border-color:rgba(148,163,184,0.40);}
.notice.dict{color:#6ee7b7;background:rgba(52,211,153,0.07);border-color:rgba(52,211,153,0.30);}
.notice.memory{color:#6ee7b7;background:rgba(52,211,153,0.08);border-color:rgba(52,211,153,0.35);}
h2,h3,h4{font-weight:700;letter-spacing:.2px}
h2{color:#e2e8f0;font-size:1.4rem}
h3{margin-top:2rem;color:#a5f3fc;border-bottom:1px solid rgba(103,232,249,0.15);padding-bottom:.4rem;}
h3.cyber{color:#fcd34d;border-bottom-color:rgba(245,158,11,0.20);}
h4{color:#cbd5e1;font-size:.98rem;margin-top:1.4rem}
.srcblock{border-left:3px solid rgba(103,232,249,0.35);padding:.65rem 1rem;margin:.55rem 0;
  background:rgba(8,16,32,0.45);border-radius:0 10px 10px 0;
  transition:background .2s, border-color .2s, transform .15s;}
.srcblock.cyber{border-left-color:rgba(245,158,11,0.45);}
.srcblock:hover{background:rgba(12,22,42,0.65);border-left-color:#67e8f9;transform:translateX(2px);}
.srcblock.cyber:hover{border-left-color:#f59e0b;}
.srcblock .t{font-weight:600;color:#e2e8f0}
.srcblock .s{color:#94a3b8;font-size:.87rem;margin:.25rem 0}
.srcblock .u a{color:#67e8f9;font-size:.82rem;word-break:break-all;
  border-bottom:1px dashed rgba(103,232,249,0.35);}
.grid{display:grid;grid-template-columns:1fr;gap:1.4rem}
@media(min-width:780px){.grid{grid-template-columns:2fr 1fr}}
.stat{display:inline-block;margin:.35rem 1.2rem .35rem 0;color:#7d8fa8;font-size:.82rem;
  text-align:left;padding:.4rem .8rem;border-radius:8px;background:rgba(8,16,32,0.45);
  border:1px solid rgba(103,232,249,0.10);transition:border-color .2s, box-shadow .25s;}
.stat b{color:#a5f3fc;font-size:1.15rem;font-weight:700;display:block;line-height:1.15;}
.stat.cyber b{color:#fcd34d;}
.stat.cyber{border-color:rgba(245,158,11,0.20)}
.stat.cyber:hover{border-color:rgba(245,158,11,0.50);box-shadow:0 0 20px rgba(245,158,11,0.15);}
.examples-group{margin-bottom:1rem}
.examples-cat{display:block;margin-bottom:.3rem;color:#67e8f9;font-size:.7rem;
  font-weight:700;letter-spacing:.7px;text-transform:uppercase;opacity:.85;}
.examples-cat.cyber{color:#fcd34d;}
.recent-item{display:flex;align-items:center;justify-content:space-between;
  padding:.55rem .8rem;margin:.35rem 0;border-radius:10px;background:rgba(8,16,32,0.5);
  border:1px solid rgba(103,232,249,0.10);transition:all .2s;font-size:.9rem;}
.recent-item:hover{background:rgba(12,22,42,0.7);border-color:rgba(103,232,249,0.35);transform:translateX(2px);}
.recent-item .rq{color:#a5f3fc;font-weight:600}
.recent-item .rm{color:#64748b;font-size:.78rem}
.charts-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:1rem;margin-top:1.4rem;}
.charts-grid.cyber .chart{border-color:rgba(245,158,11,0.15)}
.charts-grid.cyber .chart:hover{border-color:rgba(245,158,11,0.45);box-shadow:0 14px 40px rgba(245,158,11,0.15);}
.chart{border:1px solid rgba(103,232,249,0.12);border-radius:14px;padding:1rem 1.1rem;
  background:rgba(9,17,32,0.55);backdrop-filter:blur(12px) saturate(140%);
  -webkit-backdrop-filter:blur(12px) saturate(140%);box-shadow:0 8px 24px rgba(0,0,0,0.35);
  transition:border-color .2s, box-shadow .25s, transform .18s;min-height:240px;}
.chart:hover{border-color:rgba(103,232,249,0.35);box-shadow:0 14px 40px rgba(34,211,238,0.15);transform:translateY(-2px);}
.chart h5{margin:0 0 .7rem;font-size:.78rem;font-weight:700;color:#a5f3fc;letter-spacing:.6px;text-transform:uppercase;}
.charts-grid.cyber .chart h5{color:#fcd34d;}
.chart canvas{width:100%;height:190px;display:block}
.map-container{position:relative;border:1px solid rgba(103,232,249,0.20);border-radius:16px;
  overflow:hidden;background:#050b18;box-shadow:0 20px 60px rgba(0,0,0,0.5);margin-top:1rem;}
.map-toolbar{position:absolute;top:12px;right:12px;z-index:6;display:flex;gap:.4rem;flex-wrap:wrap;
  background:rgba(5,11,24,0.85);border:1px solid rgba(103,232,249,0.25);border-radius:10px;padding:6px;
  backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);}
.map-toolbar button{background:rgba(34,211,238,0.10);border:1px solid rgba(103,232,249,0.30);
  color:#a5f3fc;border-radius:7px;padding:6px 10px;font-size:.78rem;font-weight:600;cursor:pointer;
  transition:all .15s;font-family:inherit;line-height:1;}
.map-toolbar button:hover{background:rgba(34,211,238,0.25);border-color:rgba(103,232,249,0.6);
  box-shadow:0 0 12px rgba(34,211,238,0.35);}
.map-toolbar button.active{background:linear-gradient(135deg,#22d3ee,#a78bfa);color:#04121c;border-color:transparent;}
.map-toolbar .sep{width:1px;background:rgba(103,232,249,0.20);margin:2px 2px;}
.map-container svg{display:block;width:100%;height:auto;cursor:grab;transition:transform .15s;background:#0a1a2e;}
.map-container svg.dragging{cursor:grabbing;transition:none}
.map-container svg .country{fill:#244a78;stroke:#5b9bd5;stroke-width:0.7;transition:fill .2s, stroke .2s, opacity .2s;}
.map-container svg .country:hover{fill:#2f5a8d;stroke:#7dc8f0;}
.map-container svg .country.highlight{fill:url(#hlgrad);stroke:#a5f3fc;stroke-width:1.2;filter:drop-shadow(0 0 8px rgba(34,211,238,0.9));}
.map-container svg .country.highlight:hover{fill:#67e8f9;}
.map-container.light-mode{background:#e8eef4}
.map-container.light-mode svg{background:#e8eef4}
.map-container.light-mode svg .country{fill:#b8d4f0;stroke:#7ba3c8;}
.map-container.light-mode svg .country.highlight{fill:#0891b2;stroke:#0e7490;}
.map-container.filter-on svg .country:not(.highlight){opacity:0.12;}
.map-container .map-tooltip{position:absolute;padding:4px 10px;border-radius:6px;
  background:rgba(5,11,24,0.95);border:1px solid rgba(103,232,249,0.4);color:#a5f3fc;
  font-size:.78rem;pointer-events:none;opacity:0;transition:opacity .15s;white-space:nowrap;z-index:5;}
.map-container .map-tooltip.show{opacity:1}
.map-legend{display:flex;flex-wrap:wrap;gap:.6rem 1.4rem;margin-top:.8rem;font-size:.82rem;color:#94a3b8;}
.map-legend .dot{display:inline-block;width:9px;height:9px;border-radius:50%;background:#22d3ee;
  margin-right:6px;vertical-align:-1px;box-shadow:0 0 10px rgba(34,211,238,0.7);}
.map-legend b{color:#a5f3fc}
.map-empty{padding:3rem 1rem;text-align:center;color:#64748b;font-size:.9rem}
.lang-switch{display:inline-flex;gap:.3rem;align-items:center;padding:4px 6px;border-radius:8px;
  background:rgba(8,16,32,0.6);border:1px solid rgba(103,232,249,0.20);font-size:.78rem;}
.lang-switch button{background:transparent;border:0;color:#a5b4d0;padding:3px 8px;border-radius:6px;
  cursor:pointer;font-family:inherit;font-weight:600;transition:all .15s;font-size:.78rem;}
.lang-switch button:hover{color:#a5f3fc;background:rgba(34,211,238,0.10)}
.lang-switch button.active{background:linear-gradient(135deg,#22d3ee,#a78bfa);color:#04121c;}
.srcblock .trad{display:inline-block;margin-left:.5rem;background:rgba(34,211,238,0.10);
  border:1px solid rgba(103,232,249,0.30);color:#a5f3fc;font-size:.7rem;font-weight:600;
  padding:1px 7px;border-radius:999px;cursor:pointer;font-family:inherit;transition:all .15s;}
.srcblock .trad:hover{background:rgba(34,211,238,0.25);border-color:rgba(103,232,249,0.6);}
.srcblock .trad.loading{background:rgba(148,163,184,0.15);color:#94a3b8;cursor:wait;}
.srcblock .trad.done{background:rgba(52,211,153,0.15);color:#6ee7b7;cursor:default;}
.srcblock .translated{display:block;margin-top:.35rem;padding-left:.7rem;
  border-left:2px solid rgba(52,211,153,0.5);color:#a5f3fc;font-size:.88rem;}
.srcblock .translated .lbl{color:#6ee7b7;font-size:.7rem;font-weight:700;
  text-transform:uppercase;letter-spacing:.5px;display:block;margin-bottom:.15rem;}
footer{margin-top:4rem;padding:1.6rem 2rem;color:#64748b;font-size:.8rem;
  border-top:1px solid rgba(103,232,249,0.08);text-align:center;letter-spacing:.3px;}
::-webkit-scrollbar{width:10px;height:10px}
::-webkit-scrollbar-track{background:#04070f}
::-webkit-scrollbar-thumb{background:linear-gradient(180deg,#0891b2,#7c3aed);border-radius:10px;border:2px solid #04070f;}
@keyframes fadeUp{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}
.card,.srcblock,.chart,.recent-item{animation:fadeUp .35s ease both}
.searchbar.busy button{pointer-events:none;background:linear-gradient(135deg,#0891b2,#6d28d9);color:#e2e8f0;}
.searchbar.busy button::after{content:'';display:inline-block;width:.85em;height:.85em;margin-left:.5em;
  border:2px solid rgba(255,255,255,.4);border-top-color:#fff;border-radius:50%;
  vertical-align:-2px;animation:spin .7s linear infinite;}
@keyframes spin{to{transform:rotate(360deg)}}
/* --- Servicios / Portfolio (recuadros al final del panel) --- */
.services-section{margin-top:3.2rem;padding-top:2rem;border-top:1px solid rgba(103,232,249,0.15);}
.services-section h3{margin-top:0;}
.services-lead{color:#a5b4d0;font-size:.92rem;margin:0 0 1.4rem;}
.plans-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1rem;margin-bottom:2rem;}
.plan-card{border:1px solid rgba(103,232,249,0.14);border-radius:14px;padding:1.2rem 1.2rem 1.3rem;
  background:rgba(9,17,32,0.55);backdrop-filter:blur(12px) saturate(140%);
  -webkit-backdrop-filter:blur(12px) saturate(140%);box-shadow:0 8px 24px rgba(0,0,0,0.35);
  transition:border-color .2s, box-shadow .25s, transform .18s;position:relative;}
.plan-card:hover{border-color:rgba(103,232,249,0.45);transform:translateY(-3px);
  box-shadow:0 16px 42px rgba(34,211,238,0.20), 0 8px 24px rgba(0,0,0,0.45);}
.plan-card.featured{border-color:rgba(251,191,36,0.45);
  background:linear-gradient(180deg, rgba(251,191,36,0.06), rgba(9,17,32,0.55) 45%);}
.plan-card.featured:hover{box-shadow:0 16px 42px rgba(251,191,36,0.22), 0 8px 24px rgba(0,0,0,0.45);}
.plan-icon{font-size:1.6rem;line-height:1;margin-bottom:.5rem;display:block;}
.plan-name{font-weight:700;color:#e2e8f0;font-size:1rem;margin:0 0 .35rem;letter-spacing:.2px;}
.plan-desc{color:#94a3b8;font-size:.85rem;margin:0 0 .85rem;min-height:3.2em;}
.plan-price{color:#a5f3fc;font-weight:700;font-size:1.05rem;letter-spacing:.2px;}
.plan-card.featured .plan-price{color:#fcd34d;}
.plan-tag{display:inline-block;font-size:.68rem;font-weight:700;letter-spacing:.5px;text-transform:uppercase;
  padding:2px 8px;border-radius:999px;background:rgba(251,191,36,0.15);color:#fcd34d;
  border:1px solid rgba(251,191,36,0.45);margin-left:.5rem;vertical-align:2px;}
.contact-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:.7rem;margin:1.2rem 0 1rem;}
.contact-item{display:flex;align-items:center;gap:.6rem;padding:.7rem .9rem;border-radius:10px;
  background:rgba(8,16,32,0.55);border:1px solid rgba(103,232,249,0.14);transition:all .2s;font-size:.9rem;}
.contact-item:hover{border-color:rgba(103,232,249,0.45);transform:translateX(2px);background:rgba(12,22,42,0.7);}
.contact-item .icon{font-size:1.05rem;line-height:1;filter:drop-shadow(0 0 6px rgba(34,211,238,0.45));}
.contact-item a{color:#a5f3fc;word-break:break-all;}
.opsec-box{margin-top:1rem;padding:.8rem 1rem;border-radius:10px;
  background:rgba(52,211,153,0.06);border:1px solid rgba(52,211,153,0.30);}
.opsec-box p{margin:0;color:#94a3b8;font-size:.85rem;line-height:1.6;}
.opsec-box strong{color:#e2e8f0;}
.repos-row{display:flex;flex-wrap:wrap;gap:.45rem;margin-top:.7rem;}
.repos-row a{display:inline-block;padding:4px 12px;border-radius:999px;font-size:.78rem;
  background:rgba(8,16,32,0.6);border:1px solid rgba(103,232,249,0.20);color:#a5b4d0;transition:all .2s;}
.repos-row a:hover{border-color:rgba(103,232,249,0.55);color:#a5f3fc;
  box-shadow:0 0 16px rgba(34,211,238,0.25);transform:translateY(-1px);}
/* --- Historial (v1.10.0) --- */
.hist-row{display:grid;grid-template-columns:56px 90px 1fr 140px 130px;gap:.6rem;
  align-items:center;padding:.7rem .9rem;margin:.4rem 0;border-radius:10px;
  background:rgba(8,16,32,0.5);border:1px solid rgba(103,232,249,0.10);
  transition:all .2s;font-size:.9rem;}
.hist-row:hover{background:rgba(12,22,42,0.7);border-color:rgba(103,232,249,0.35);transform:translateX(2px);}
.hist-row .hid{color:#6ee7b7;font-weight:700;font-family:'SF Mono',Menlo,monospace;font-size:.82rem;}
.hist-row .hcat{font-size:.75rem;font-weight:600;letter-spacing:.3px;text-align:center;}
.hist-row .hcat.crime{color:#93c5fd}
.hist-row .hcat.cyber{color:#fcd34d}
.hist-row .hq{color:#a5f3fc;font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.hist-row .hq a{color:inherit}
.hist-row .hq a:hover{color:#a5f3fc}
.hist-row .hn{color:#7d8fa8;font-size:.8rem;text-align:right;font-family:'SF Mono',Menlo,monospace;}
.hist-row .ha{display:flex;gap:.35rem;justify-content:flex-end;}
.hist-row .ha a{font-size:.74rem;padding:3px 9px;border-radius:999px;
  background:rgba(34,211,238,0.08);border:1px solid rgba(103,232,249,0.25);color:#a5f3fc;transition:all .15s;}
.hist-row .ha a:hover{background:rgba(34,211,238,0.22);border-color:rgba(103,232,249,0.6);}
.hist-row .ha a.live{background:rgba(251,191,36,0.10);border-color:rgba(251,191,36,0.35);color:#fcd34d;}
.hist-row .ha a.live:hover{background:rgba(251,191,36,0.25);border-color:rgba(251,191,36,0.7);}
.hist-head{display:grid;grid-template-columns:56px 90px 1fr 140px 130px;gap:.6rem;
  padding:.4rem .9rem;margin-bottom:.4rem;color:#64748b;font-size:.72rem;text-transform:uppercase;
  letter-spacing:.7px;font-weight:700;}
.hist-filters{display:flex;gap:.5rem;flex-wrap:wrap;align-items:center;margin:1rem 0 1.4rem;}
.hist-filters input{padding:.55rem .9rem;font-size:.88rem;color:#e2e8f0;
  background:rgba(8,16,32,0.55);border:1px solid rgba(103,232,249,0.20);
  border-radius:9px;outline:none;font-family:inherit;flex:1;min-width:200px;}
.hist-filters input:focus{border-color:rgba(103,232,249,0.7);
  box-shadow:0 0 0 2px rgba(34,211,238,0.15);}
.hist-filters select{padding:.55rem .9rem;font-size:.88rem;color:#e2e8f0;
  background:rgba(8,16,32,0.55);border:1px solid rgba(103,232,249,0.20);
  border-radius:9px;outline:none;font-family:inherit;}
.hist-filters button{padding:.55rem 1.1rem;font-size:.88rem;font-weight:600;color:#04121c;
  background:linear-gradient(135deg,#22d3ee,#a78bfa);border:0;border-radius:9px;cursor:pointer;
  font-family:inherit;transition:transform .12s, filter .2s;}
.hist-filters button:hover{transform:translateY(-1px);filter:brightness(1.08);}
.pagination{display:flex;gap:.5rem;justify-content:center;margin:1.6rem 0 0;flex-wrap:wrap;}
.pagination a,.pagination span{padding:.5rem .9rem;border-radius:8px;font-size:.85rem;
  background:rgba(8,16,32,0.5);border:1px solid rgba(103,232,249,0.18);color:#a5b4d0;transition:all .15s;}
.pagination a:hover{background:rgba(34,211,238,0.12);border-color:rgba(103,232,249,0.5);color:#a5f3fc;}
.pagination span.cur{background:linear-gradient(135deg,#22d3ee,#a78bfa);color:#04121c;
  border-color:transparent;font-weight:700;}
/* --- Colores por tipo CYBER (v1.10.1) --- */
.kind-legend{display:flex;flex-wrap:wrap;gap:.45rem .6rem;margin:.9rem 0 1.1rem;}
.kind-chip{display:inline-flex;align-items:center;gap:.4rem;padding:3px 11px;border-radius:999px;font-size:.76rem;font-weight:600;letter-spacing:.2px;background:rgba(8,16,32,0.6);border:1px solid rgba(148,163,184,0.25);color:#cbd5e1;}
.kind-chip .dot{display:inline-block;width:9px;height:9px;border-radius:50%;background:#94a3b8;}
.tag.k-grupos{background:rgba(167,139,250,0.16);color:#a78bfa;border-color:rgba(167,139,250,0.50);}
.card.k-grupos{border-left:4px solid #a78bfa;}
.card.k-grupos:hover{border-left-color:#a78bfa;}
.srcblock.k-grupos{border-left-color:rgba(167,139,250,0.70);}
.srcblock.k-grupos:hover{border-left-color:#a78bfa;}
.pill.k-grupos{border-color:rgba(167,139,250,0.55);color:#a78bfa;}
.pill.k-grupos:hover{border-color:#a78bfa;color:#a78bfa;box-shadow:0 0 16px rgba(167,139,250,0.35);}
.kind-chip.k-grupos{border-color:rgba(167,139,250,0.55);color:#a78bfa;}
.kind-chip.k-grupos .dot{background:#a78bfa;box-shadow:0 0 8px rgba(167,139,250,0.7);}
.tag.k-ransomware{background:rgba(239,68,68,0.16);color:#ef4444;border-color:rgba(239,68,68,0.50);}
.card.k-ransomware{border-left:4px solid #ef4444;}
.card.k-ransomware:hover{border-left-color:#ef4444;}
.srcblock.k-ransomware{border-left-color:rgba(239,68,68,0.70);}
.srcblock.k-ransomware:hover{border-left-color:#ef4444;}
.pill.k-ransomware{border-color:rgba(239,68,68,0.55);color:#ef4444;}
.pill.k-ransomware:hover{border-color:#ef4444;color:#ef4444;box-shadow:0 0 16px rgba(239,68,68,0.35);}
.kind-chip.k-ransomware{border-color:rgba(239,68,68,0.55);color:#ef4444;}
.kind-chip.k-ransomware .dot{background:#ef4444;box-shadow:0 0 8px rgba(239,68,68,0.7);}
.tag.k-malware{background:rgba(251,146,60,0.16);color:#fb923c;border-color:rgba(251,146,60,0.50);}
.card.k-malware{border-left:4px solid #fb923c;}
.card.k-malware:hover{border-left-color:#fb923c;}
.srcblock.k-malware{border-left-color:rgba(251,146,60,0.70);}
.srcblock.k-malware:hover{border-left-color:#fb923c;}
.pill.k-malware{border-color:rgba(251,146,60,0.55);color:#fb923c;}
.pill.k-malware:hover{border-color:#fb923c;color:#fb923c;box-shadow:0 0 16px rgba(251,146,60,0.35);}
.kind-chip.k-malware{border-color:rgba(251,146,60,0.55);color:#fb923c;}
.kind-chip.k-malware .dot{background:#fb923c;box-shadow:0 0 8px rgba(251,146,60,0.7);}
.tag.k-botnets{background:rgba(34,211,238,0.16);color:#22d3ee;border-color:rgba(34,211,238,0.50);}
.card.k-botnets{border-left:4px solid #22d3ee;}
.card.k-botnets:hover{border-left-color:#22d3ee;}
.srcblock.k-botnets{border-left-color:rgba(34,211,238,0.70);}
.srcblock.k-botnets:hover{border-left-color:#22d3ee;}
.pill.k-botnets{border-color:rgba(34,211,238,0.55);color:#22d3ee;}
.pill.k-botnets:hover{border-color:#22d3ee;color:#22d3ee;box-shadow:0 0 16px rgba(34,211,238,0.35);}
.kind-chip.k-botnets{border-color:rgba(34,211,238,0.55);color:#22d3ee;}
.kind-chip.k-botnets .dot{background:#22d3ee;box-shadow:0 0 8px rgba(34,211,238,0.7);}
.tag.k-ddos{background:rgba(250,204,21,0.16);color:#facc15;border-color:rgba(250,204,21,0.50);}
.card.k-ddos{border-left:4px solid #facc15;}
.card.k-ddos:hover{border-left-color:#facc15;}
.srcblock.k-ddos{border-left-color:rgba(250,204,21,0.70);}
.srcblock.k-ddos:hover{border-left-color:#facc15;}
.pill.k-ddos{border-color:rgba(250,204,21,0.55);color:#facc15;}
.pill.k-ddos:hover{border-color:#facc15;color:#facc15;box-shadow:0 0 16px rgba(250,204,21,0.35);}
.kind-chip.k-ddos{border-color:rgba(250,204,21,0.55);color:#facc15;}
.kind-chip.k-ddos .dot{background:#facc15;box-shadow:0 0 8px rgba(250,204,21,0.7);}
.tag.k-campanas{background:rgba(52,211,153,0.16);color:#34d399;border-color:rgba(52,211,153,0.50);}
.card.k-campanas{border-left:4px solid #34d399;}
.card.k-campanas:hover{border-left-color:#34d399;}
.srcblock.k-campanas{border-left-color:rgba(52,211,153,0.70);}
.srcblock.k-campanas:hover{border-left-color:#34d399;}
.pill.k-campanas{border-color:rgba(52,211,153,0.55);color:#34d399;}
.pill.k-campanas:hover{border-color:#34d399;color:#34d399;box-shadow:0 0 16px rgba(52,211,153,0.35);}
.kind-chip.k-campanas{border-color:rgba(52,211,153,0.55);color:#34d399;}
.kind-chip.k-campanas .dot{background:#34d399;box-shadow:0 0 8px rgba(52,211,153,0.7);}
.tag.k-otros{background:rgba(148,163,184,0.16);color:#94a3b8;border-color:rgba(148,163,184,0.50);}
.card.k-otros{border-left:4px solid #94a3b8;}
.card.k-otros:hover{border-left-color:#94a3b8;}
.srcblock.k-otros{border-left-color:rgba(148,163,184,0.70);}
.srcblock.k-otros:hover{border-left-color:#94a3b8;}
.pill.k-otros{border-color:rgba(148,163,184,0.55);color:#94a3b8;}
.pill.k-otros:hover{border-color:#94a3b8;color:#94a3b8;box-shadow:0 0 16px rgba(148,163,184,0.35);}
.kind-chip.k-otros{border-color:rgba(148,163,184,0.55);color:#94a3b8;}
.kind-chip.k-otros .dot{background:#94a3b8;box-shadow:0 0 8px rgba(148,163,184,0.7);}
/* --- Grupos / gráficos (v1.12.0) --- */
.kfilt{cursor:pointer;font-family:inherit;user-select:none}
.kfilt.active{outline:2px solid currentColor;outline-offset:1px}
.gitem small{opacity:.7;margin-left:.35rem}
.gcharts{display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:1rem;margin:1rem 0 1.4rem}
.gcharts .chart{min-height:0}
.gcharts .chart svg{display:block}
.gsel{padding:.6rem .9rem;font-size:.9rem;color:#e2e8f0;background:rgba(8,16,32,0.55);
  border:1px solid rgba(103,232,249,0.20);border-radius:9px;min-width:280px;max-width:100%;font-family:inherit}
.gsel option,.gsel optgroup{background:#0b1426;color:#e2e8f0}
.gpick{display:flex;gap:.6rem;flex-wrap:wrap;align-items:center;margin:.4rem 0 1rem}
.gfilterbox{width:100%;max-width:420px;padding:.6rem .9rem;font-size:.9rem;color:#e2e8f0;
  background:rgba(8,16,32,0.55);border:1px solid rgba(103,232,249,0.20);border-radius:9px;outline:none;font-family:inherit}
.gtable{width:100%;border-collapse:collapse;font-size:.84rem;margin-top:.6rem}
.gtable th{color:#64748b;text-align:left;font-size:.72rem;text-transform:uppercase;letter-spacing:.6px;padding:.3rem .5rem}
.gtable td{padding:.3rem .5rem;border-top:1px solid rgba(103,232,249,0.08);color:#cbd5e1}
details.gdet{margin:1.2rem 0}
details.gdet summary{cursor:pointer;color:#a5f3fc;font-weight:600}
/* --- Mensajes estilo Andrómeda (v1.13.0) --- */
.fstats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:.9rem;margin:1rem 0 1.2rem}
.fstat{background:rgba(0,0,0,0.55);backdrop-filter:blur(8px);border-radius:14px;padding:.7rem 1rem;text-align:center;border-top:3px solid}
.fstat h2{font-size:1.9rem;margin:0;color:#fff}
.fstat p{margin:0;font-size:.7rem;text-transform:uppercase;color:#aaa;letter-spacing:.6px}
.fstat.t{border-top-color:#00ffaa}.fstat.d{border-top-color:#ffaa00}.fstat.m1{border-top-color:#ff5370}.fstat.m2{border-top-color:#aa66ff}
.msg-card{background:rgba(18,23,37,0.85);border:1px solid rgba(103,232,249,0.10);border-left:4px solid #64748b;
  border-radius:14px;padding:.85rem 1.1rem;margin:.7rem 0;transition:transform .15s,background .2s}
.msg-card:hover{transform:translateX(3px);background:rgba(26,31,48,0.95)}
.msg-head{display:flex;flex-wrap:wrap;gap:.35rem .5rem;align-items:center}
.msg-date{color:#00ffaa;font-size:.8rem;font-family:'SF Mono',Menlo,monospace}
.msg-badge{display:inline-block;padding:2px 10px;border-radius:999px;font-size:.72rem;font-weight:700;border:1px solid}
.msg-flag{font-size:1rem}
.msg-meta{color:#8892b0;font-size:.8rem;margin:.3rem 0}
.msg-text{color:#e0e5f0;white-space:pre-wrap;word-break:break-word;margin:.4rem 0;font-size:.92rem}
.msg-more summary{cursor:pointer;color:#a5f3fc;font-size:.82rem}
.msg-kw{color:#fca5a5;font-size:.8rem}
.msg-iocs{margin:.3rem 0}
.msg-iocs .pill.ip{color:#ffaa00;font-family:monospace}
.msg-foot{display:flex;gap:.8rem;align-items:center;font-size:.82rem;margin-top:.4rem}
.msg-card .trad{background:rgba(34,211,238,0.10);border:1px solid rgba(103,232,249,0.30);color:#a5f3fc;font-size:.72rem;
  font-weight:600;padding:2px 9px;border-radius:999px;cursor:pointer;font-family:inherit}
.msg-card .trad.done{background:rgba(52,211,153,0.15);color:#6ee7b7;cursor:default}
.msg-card .translated{display:block;margin:.35rem 0;padding-left:.7rem;border-left:2px solid rgba(52,211,153,0.5);color:#a5f3fc;font-size:.88rem;white-space:pre-wrap}
.msg-card .translated .lbl{color:#6ee7b7;font-size:.7rem;font-weight:700;text-transform:uppercase;display:block}
/* --- Escáner de Telegram (v1.14.0) --- */
[hidden]{display:none!important}
.scan-card{border:1px solid rgba(52,211,153,0.35);border-radius:14px;padding:1rem 1.3rem;margin:1rem 0 1.4rem;
  background:linear-gradient(135deg,rgba(52,211,153,0.07),rgba(9,17,32,0.6) 55%)}
.scan-form{display:flex;flex-wrap:wrap;gap:.6rem;align-items:center;margin:.6rem 0}
.scan-form select{padding:.55rem .8rem;font-size:.86rem;color:#e2e8f0;background:rgba(8,16,32,0.6);
  border:1px solid rgba(103,232,249,0.22);border-radius:9px;font-family:inherit}
.scan-form select option{background:#0b1426;color:#e2e8f0}
.scan-go{padding:.7rem 1.4rem;font-size:.95rem;font-weight:700;color:#04121c;border:0;border-radius:11px;cursor:pointer;
  background:linear-gradient(135deg,#34d399,#22d3ee);box-shadow:0 6px 22px rgba(52,211,153,0.35);font-family:inherit;
  transition:transform .12s,filter .2s}
.scan-go:hover{transform:translateY(-2px);filter:brightness(1.08)}
.scan-stop{padding:.55rem 1.1rem;font-size:.85rem;font-weight:700;color:#fff;background:#b91c1c;border:0;border-radius:9px;cursor:pointer;font-family:inherit}
.pbar{position:relative;height:22px;border-radius:11px;background:rgba(148,163,184,0.18);overflow:hidden;margin:.6rem 0}
.pbar i{display:block;height:100%;background:linear-gradient(90deg,#34d399,#22d3ee);transition:width .5s}
.pbar span{position:absolute;inset:0;text-align:center;font-size:.75rem;font-weight:700;line-height:22px;color:#fff}
.scan-log{list-style:none;margin:.4rem 0 .8rem;padding:0;font-family:'SF Mono',Menlo,monospace;font-size:.76rem;color:#94a3b8;max-height:180px;overflow:auto}
/* --- Panel único + modo ahorro (v1.15.0) --- */
.tgnav{position:sticky;top:58px;z-index:9;display:flex;flex-wrap:wrap;gap:.5rem;padding:.5rem .7rem;margin:.6rem 0 1rem;
  background:rgba(6,12,24,0.92);border:1px solid rgba(103,232,249,0.15);border-radius:10px}
.tgnav a{padding:3px 12px;border-radius:999px;font-size:.82rem;font-weight:600;color:#a5f3fc;border:1px solid rgba(103,232,249,0.25)}
.tgnav a:hover{background:rgba(34,211,238,0.15)}
section[id]{scroll-margin-top:110px}
.scan-form input[type=text],.scan-form input:not([type]){padding:.45rem .6rem;font-size:.85rem;color:#e2e8f0;background:rgba(8,16,32,0.6);
  border:1px solid rgba(103,232,249,0.22);border-radius:8px;font-family:inherit;text-align:center}
.chips{display:flex;flex-wrap:wrap;gap:.35rem;margin:.5rem 0}
.chip{display:inline-block;padding:2px 9px;border-radius:8px;font-size:.76rem;background:rgba(8,16,32,0.65);
  border:1px solid rgba(103,232,249,0.18);color:#cbd5e1}
.chip b{color:#a5f3fc;font-weight:600;margin-right:.25rem}
.pill.ok{border-color:rgba(52,211,153,0.6);color:#6ee7b7}
.eco-btn{background:rgba(52,211,153,0.12);border:1px solid rgba(52,211,153,0.4);color:#6ee7b7;border-radius:8px;
  padding:4px 10px;font-size:.76rem;font-weight:700;cursor:pointer;font-family:inherit}
.eco #bg{display:none}
.eco *{backdrop-filter:none!important;-webkit-backdrop-filter:none!important}
.eco .card,.eco .srcblock,.eco .chart,.eco .recent-item,.eco .msg-card{animation:none!important;transition:none!important}
.eco header{background:rgba(6,12,24,0.97)!important}
/* --- Botones de limpiar (v1.17.0) --- */
.clear-form{display:inline-block;margin:0 .3rem;vertical-align:middle}
.clear-btn{background:rgba(185,28,28,0.15);border:1px solid rgba(239,68,68,0.5);color:#fca5a5;border-radius:8px;
  padding:4px 11px;font-size:.76rem;font-weight:700;cursor:pointer;font-family:inherit}
.clear-btn:hover{background:#b91c1c;color:#fff}
.clear-mini{background:transparent;border:1px solid rgba(239,68,68,0.35);color:#fca5a5;border-radius:999px;
  padding:1px 8px;font-size:.72rem;cursor:pointer;font-family:inherit}
.clear-mini:hover{background:#b91c1c;color:#fff}
/* --- Buscador individual + directorio (v1.18.0) --- */
.scan-group{margin-top:1.1rem;padding-top:.9rem;border-top:1px solid rgba(103,232,249,0.15)}
.scan-group h4{margin:.2rem 0 .3rem}
.scan-gforms{display:flex;flex-direction:column;gap:.6rem}
.scan-form input[list],.scan-form input[name=grupo]{padding:.5rem .7rem;font-size:.86rem;color:#e2e8f0;background:rgba(8,16,32,0.6);
  border:1px solid rgba(103,232,249,0.22);border-radius:8px;font-family:inherit}
/* --- v1.20.0: orden visual + traducción automática --- */
body{background-color:#02040a;background-attachment:fixed;min-height:100vh}
section[id]{margin-bottom:2.2rem}
.tgnav a.on{background:rgba(34,211,238,0.22);border-color:rgba(103,232,249,0.75);color:#ecfeff}
.scan-card .scan-form{gap:.7rem 1.1rem;align-items:center}
.scan-card .scan-form label{display:inline-flex;align-items:center;gap:.45rem;white-space:nowrap}
.scan-card .scan-form select{min-height:38px}
.scan-card .scan-form input[name=grupo]{flex:1 1 260px;text-align:left;min-height:38px;min-width:0}
.scan-card .scan-form .scan-go{margin-left:auto}
.scan-gforms{gap:1rem}
.scan-gforms .scan-form{padding:.7rem .9rem;border:1px solid rgba(103,232,249,0.12);border-radius:10px;background:rgba(6,12,24,0.35);margin:0}
.gitems{max-height:340px;overflow-y:auto;padding:.6rem .7rem;margin-top:.6rem;border:1px solid rgba(103,232,249,0.15);
  border-radius:10px;background:rgba(6,12,24,0.45)}
.gitems .pill{margin:2px}
.autotr{display:flex;flex-wrap:wrap;align-items:center;gap:.5rem 1rem;margin:.7rem 0 .9rem;padding:.6rem .9rem;
  border:1px solid rgba(52,211,153,0.35);border-radius:10px;background:rgba(6,40,30,0.25);font-size:.85rem}
.autotr-sw{display:inline-flex;align-items:center;gap:.45rem;font-weight:700;color:#6ee7b7;cursor:pointer}
.autotr-sw input{flex:none;min-width:0}
.autotr small{flex-basis:100%}
.lang-badge{display:inline-block;padding:1px 8px;border-radius:999px;font-size:.7rem;font-weight:700;color:#fcd34d;
  border:1px solid rgba(252,211,77,0.5);background:rgba(252,211,77,0.10)}
.msg-card.is-translated .msg-text{opacity:.62;font-size:.82rem}
.msg-card .translated{font-size:.95rem;color:#e0f7ff}
.notice.info{color:#bae6fd;background:rgba(14,116,144,0.14);border-color:rgba(56,189,248,0.35)}
html{scroll-behavior:smooth}
::-webkit-scrollbar{width:10px;height:10px}
::-webkit-scrollbar-track{background:rgba(6,12,24,0.6)}
::-webkit-scrollbar-thumb{background:rgba(103,232,249,0.25);border-radius:8px}
::-webkit-scrollbar-thumb:hover{background:rgba(103,232,249,0.45)}
body>main h2:first-of-type,main>h2:first-child{font-size:1.7rem;background:linear-gradient(90deg,#67e8f9,#a78bfa);
  -webkit-background-clip:text;background-clip:text;color:transparent;margin-bottom:.4rem}
section[id]>h3{display:flex;align-items:center;gap:.5rem;font-size:1.25rem;position:relative;padding-bottom:.55rem;border-bottom:0}
section[id]>h3::after{content:'';position:absolute;left:0;right:0;bottom:0;height:2px;border-radius:2px;
  background:linear-gradient(90deg,rgba(103,232,249,0.55),rgba(167,139,250,0.35),transparent)}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:.8rem;margin:.9rem 0 .4rem}
.kpi{position:relative;display:flex;flex-direction:column;gap:.1rem;padding:.8rem 1rem;border-radius:14px;overflow:hidden;
  background:linear-gradient(160deg,rgba(14,24,46,0.85),rgba(6,12,24,0.85));border:1px solid rgba(103,232,249,0.16);
  transition:transform .18s,border-color .2s,box-shadow .25s}
.kpi:hover{transform:translateY(-2px);border-color:rgba(103,232,249,0.45);box-shadow:0 10px 28px rgba(34,211,238,0.12)}
.kpi .ico{position:absolute;right:.7rem;top:.5rem;font-size:1.5rem;opacity:.35}
.kpi b{font-size:1.45rem;color:#f1f5f9;letter-spacing:.2px;padding-right:2rem;white-space:nowrap}
.kpi small{font-size:.68rem;text-transform:uppercase;letter-spacing:.7px;color:#7dd3fc}
.msg-card{border-radius:12px}
.chart{border-radius:14px}
#totop{position:fixed;right:1.2rem;bottom:1.2rem;z-index:20;width:42px;height:42px;border-radius:50%;border:1px solid rgba(103,232,249,0.5);
  background:rgba(6,12,24,0.9);color:#a5f3fc;font-size:1.2rem;font-weight:700;cursor:pointer;opacity:0;pointer-events:none;
  transform:translateY(8px);transition:opacity .2s,transform .2s,background .2s}
#totop.show{opacity:1;pointer-events:auto;transform:none}
#totop:hover{background:rgba(34,211,238,0.25)}
/* lista en vivo de canales verificados */
.scan-live{margin:1rem 0;padding:.8rem 1rem;border:1px solid rgba(103,232,249,0.18);border-radius:12px;background:rgba(6,12,24,0.45)}
.scan-live h4{margin:0 0 .6rem;color:#a5f3fc}
.live-filters{display:flex;flex-wrap:wrap;gap:.4rem;align-items:center;margin-bottom:.6rem}
.live-filters button{padding:.25rem .7rem;font-size:.76rem;border-radius:999px;cursor:pointer;color:#cbd5e1;font-family:inherit;
  background:rgba(8,16,32,0.7);border:1px solid rgba(103,232,249,0.25)}
.live-filters button.on{background:rgba(34,211,238,0.22);border-color:rgba(103,232,249,0.7);color:#ecfeff}
.live-filters input{flex:1 1 180px;min-width:0;padding:.3rem .7rem;font-size:.8rem}
.scan-live-list{list-style:none;margin:0;padding:0;max-height:420px;overflow:auto;font-family:'SF Mono',Menlo,monospace;font-size:.78rem}
.scan-live-list li{padding:.22rem .4rem;border-bottom:1px solid rgba(103,232,249,0.07);color:#94a3b8}
.scan-live-list li b{color:#e2e8f0;font-weight:600}
.scan-live-list li.st-ok b{color:#6ee7b7}
.scan-live-list li.st-error b{color:#fca5a5}
.scan-live-list li.st-inactivo b,.scan-live-list li.st-sin_preview b,.scan-live-list li.st-vacio b{color:#fcd34d}
.scan-live-list li a{text-decoration:none}
.scan-card .scan-form .scan-go.alt,.scan-go.alt{margin-left:0;color:#a5f3fc;background:rgba(14,116,144,0.25);border:1px solid rgba(103,232,249,0.5);box-shadow:none}
.scan-go.alt:hover{background:rgba(34,211,238,0.25)}
.listadd-form textarea{width:100%;box-sizing:border-box;padding:.6rem .8rem;font-size:.85rem;color:#e2e8f0;background:rgba(8,16,32,0.6);
  border:1px solid rgba(103,232,249,0.22);border-radius:8px;font-family:'SF Mono',Menlo,monospace;resize:vertical}
.listadd-btns{display:flex;flex-wrap:wrap;gap:.6rem;margin-top:.6rem;align-items:center}
/* --- v1.21.0: acento rojo (acción y énfasis) --- */
::selection{background:rgba(239,68,68,0.45);color:#fff}
:focus-visible{outline:2px solid #f87171;outline-offset:2px}
a:hover{color:#fda4af}
header::after{background:linear-gradient(90deg,transparent,#ef4444,#22d3ee 60%,transparent);opacity:.75}
header h1{background:linear-gradient(90deg,#a5f3fc,#67e8f9 28%,#fda4af 62%,#f87171);-webkit-background-clip:text;background-clip:text;
  color:transparent;filter:drop-shadow(0 0 14px rgba(248,113,113,0.28))}
header .ver{color:#fecaca;background:rgba(239,68,68,0.12);border-color:rgba(248,113,113,0.40)}
#bg-overlay{background:radial-gradient(800px 500px at 85% 5%,rgba(239,68,68,0.14),transparent 60%),
  radial-gradient(700px 500px at 12% 90%,rgba(34,211,238,0.10),transparent 60%),radial-gradient(600px 400px at 50% 50%,rgba(168,85,247,0.05),transparent 70%)}
.mode-switch button.active-crime{background:linear-gradient(135deg,#f43f5e,#be123c);color:#fff}
.searchbar button{color:#fff;background:linear-gradient(135deg,#991b1b,#b91c1c 50%,#dc2626);
  box-shadow:0 6px 24px rgba(239,68,68,0.35),inset 0 1px 0 rgba(255,255,255,0.18)}
.searchbar button:hover{box-shadow:0 10px 32px rgba(239,68,68,0.55),inset 0 1px 0 rgba(255,255,255,0.28)}
.searchbar input:focus{border-color:rgba(248,113,113,0.75);box-shadow:0 0 0 3px rgba(239,68,68,0.18),0 0 40px rgba(239,68,68,0.20)}
main>h2:first-child,main>h2:first-of-type{width:fit-content;background:linear-gradient(90deg,#67e8f9,#fda4af 62%,#f87171);-webkit-background-clip:text;background-clip:text;color:transparent}
section[id]>h3::before{content:'';flex:none;width:5px;height:1.1em;border-radius:3px;background:linear-gradient(#f87171,#b91c1c)}
section[id]>h3::after{background:linear-gradient(90deg,rgba(248,113,113,0.65),rgba(167,139,250,0.30),transparent)}
.tgnav{border-color:rgba(248,113,113,0.22)}
.tgnav a:hover{background:rgba(239,68,68,0.16);border-color:rgba(248,113,113,0.5);color:#fff}
.tgnav a.on{background:rgba(239,68,68,0.28);border-color:#f87171;color:#fff}
.kpi:nth-child(odd){border-top:3px solid #ef4444}
.kpi:nth-child(even){border-top:3px solid #22d3ee}
.kpi:nth-child(odd):hover{border-color:rgba(248,113,113,0.6);box-shadow:0 10px 28px rgba(239,68,68,0.20)}
.kpi:nth-child(odd) small{color:#fda4af}
.scan-card{border-color:rgba(248,113,113,0.40);background:linear-gradient(135deg,rgba(220,38,38,0.10),rgba(9,17,32,0.6) 55%)}
.scan-go{color:#fff;background:linear-gradient(135deg,#991b1b,#b91c1c 50%,#dc2626);box-shadow:0 6px 22px rgba(239,68,68,0.38)}
.scan-card .scan-form .scan-go.alt,.scan-go.alt{color:#fecaca;background:rgba(220,38,38,0.14);border:1px solid rgba(248,113,113,0.6);box-shadow:none}
.scan-go.alt:hover{background:rgba(239,68,68,0.28)}
.pbar i{background:linear-gradient(90deg,#b91c1c,#ef4444 60%,#fb923c)}
.live-filters button:hover{border-color:rgba(248,113,113,0.6)}
.hist-filters button{color:#fff;background:linear-gradient(135deg,#991b1b,#b91c1c 50%,#dc2626);box-shadow:0 4px 16px rgba(239,68,68,0.30)}
.live-filters button.on{background:rgba(239,68,68,0.25);border-color:#f87171;color:#fff}
::-webkit-scrollbar-thumb{background:rgba(248,113,113,0.32)}
::-webkit-scrollbar-thumb:hover{background:rgba(248,113,113,0.55)}
#easy-btn{background:rgba(103,232,249,0.10);border-color:rgba(103,232,249,0.40);color:#a5f3fc}
html.easy #easy-btn{background:rgba(239,68,68,0.22);border-color:#f87171;color:#fff}
/* --- lectura fácil (dislexia / TDAH): más aire, tipografía clara, sin movimiento --- */
html.easy body{font-family:Verdana,Tahoma,'Trebuchet MS',sans-serif;font-size:17px;line-height:1.85;letter-spacing:.03em;word-spacing:.12em}
html.easy p,html.easy li,html.easy td,html.easy label,html.easy .muted{line-height:1.85}
html.easy p{max-width:100ch}
html.easy .muted{color:#c3cfdf}
html.easy a{text-decoration:underline;text-underline-offset:3px}
html.easy #bg,html.easy #bg-overlay{display:none}
html.easy *,html.easy *::before,html.easy *::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}
html.easy .kpi:hover,html.easy .card:hover,html.easy .scan-go:hover{transform:none}
html.easy .tgnav a,html.easy .pill,html.easy .tag{font-size:.95rem;padding:.4rem .9rem}
html.easy .msg-card{padding:1rem 1.2rem}
html.easy .msg-card .msg-text,html.easy .msg-card .translated{font-size:1.02rem;line-height:1.9}
html.easy .msg-grid{gap:1.2rem}
html.easy section[id]{margin-bottom:3rem}
html.easy button,html.easy select,html.easy input,html.easy textarea{font-family:inherit;font-size:1rem}
/* --- v1.21.0: buscador, herramientas, repos --- */
.card[hidden]{display:none}
.kbd-hint{font-size:.8rem;margin:.2rem 0 1rem}
kbd{display:inline-block;padding:1px 7px;font-size:.75rem;font-family:'SF Mono',Menlo,monospace;color:#fecaca;background:rgba(239,68,68,0.12);
  border:1px solid rgba(248,113,113,0.45);border-bottom-width:2px;border-radius:6px}
.sugg{position:absolute;left:0;right:6.5rem;top:calc(100% + 4px);z-index:30;list-style:none;margin:0;padding:.3rem;border-radius:12px;
  background:rgba(8,14,28,0.98);border:1px solid rgba(248,113,113,0.45);box-shadow:0 14px 40px rgba(0,0,0,0.55);max-height:320px;overflow:auto}
.sugg li{display:flex;justify-content:space-between;gap:1rem;padding:.5rem .8rem;border-radius:8px;cursor:pointer;color:#e2e8f0}
.sugg li em{font-style:normal;font-size:.7rem;text-transform:uppercase;letter-spacing:.5px;color:#fda4af;align-self:center}
.sugg li:hover,.sugg li.on{background:rgba(239,68,68,0.22);color:#fff}
.localbox{margin:.6rem 0;padding:.6rem .9rem;border-radius:10px;border:1px solid rgba(103,232,249,0.25);background:rgba(14,116,144,0.12);font-size:.9rem}
.localbox a{margin-right:.4rem}
.srcpanel{margin:.6rem 0 1rem;border:1px solid rgba(103,232,249,0.18);border-radius:12px;padding:.5rem .9rem;background:rgba(6,12,24,0.45)}
.srcpanel summary{cursor:pointer;color:#cbd5e1;font-size:.88rem}
.srcpanel .ok{color:#6ee7b7;font-weight:700}.srcpanel .bad{color:#fca5a5;font-weight:700}
.rtools{display:flex;flex-wrap:wrap;gap:.5rem .8rem;align-items:center;margin:.8rem 0;padding:.6rem .8rem;border-radius:12px;
  border:1px solid rgba(248,113,113,0.30);background:rgba(220,38,38,0.07)}
.rtools input[type=text],.rtools input:not([type]),.rtools select{padding:.45rem .7rem;font-size:.85rem;color:#e2e8f0;background:rgba(8,16,32,0.7);
  border:1px solid rgba(103,232,249,0.25);border-radius:8px;font-family:inherit}
.rtools input:not([type]){flex:1 1 200px;min-width:0}
.rtools label{font-size:.85rem;color:#cbd5e1;display:inline-flex;align-items:center;gap:.35rem}
.rexp{margin-left:auto;font-size:.85rem}.rexp a{margin-left:.5rem;padding:.2rem .6rem;border-radius:999px;border:1px solid rgba(248,113,113,0.5);color:#fecaca}
.rexp a:hover{background:rgba(239,68,68,0.25);color:#fff}
#pal{position:fixed;inset:0;z-index:100;background:rgba(2,4,10,0.72);backdrop-filter:blur(3px);display:flex;justify-content:center;align-items:flex-start;padding-top:12vh}
#pal[hidden]{display:none}
.pal-box{width:min(680px,92vw);border-radius:16px;overflow:hidden;background:#09111f;border:1px solid rgba(248,113,113,0.55);box-shadow:0 24px 80px rgba(0,0,0,0.7)}
.pal-box input{width:100%;box-sizing:border-box;padding:1rem 1.2rem;font-size:1.05rem;color:#f1f5f9;background:transparent;border:0;border-bottom:1px solid rgba(248,113,113,0.35);outline:none;font-family:inherit}
.pal-box ul{list-style:none;margin:0;padding:.4rem;max-height:52vh;overflow:auto}
.pal-box li{padding:.6rem .9rem;border-radius:9px;cursor:pointer;color:#dbe4f0}
.pal-box li.on,.pal-box li:hover{background:rgba(239,68,68,0.25);color:#fff}
.toolsh{background:linear-gradient(90deg,#67e8f9,#fda4af 62%,#f87171);-webkit-background-clip:text;background-clip:text;color:transparent;width:fit-content}
.tools-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,430px),1fr));gap:1rem;margin-top:1rem}
.tool-card{padding:1rem 1.2rem;border-radius:14px;border:1px solid rgba(248,113,113,0.28);background:linear-gradient(135deg,rgba(220,38,38,0.07),rgba(9,17,32,0.6) 55%)}
.tool-card.wide{grid-column:1/-1}
.tool-card h3{margin:.1rem 0 .7rem;color:#fecaca;border:0;font-size:1.05rem}
.tool-card textarea,.tool-card input{width:100%;box-sizing:border-box;padding:.6rem .8rem;font-size:.85rem;color:#e2e8f0;background:rgba(8,16,32,0.65);
  border:1px solid rgba(103,232,249,0.22);border-radius:8px;font-family:'SF Mono',Menlo,monospace;resize:vertical}
.tool-row{display:flex;flex-wrap:wrap;gap:.5rem .9rem;align-items:center;margin:.6rem 0;font-size:.85rem;color:#cbd5e1}
.tool-row label{display:inline-flex;gap:.35rem;align-items:center}
.tool-row input[type=checkbox]{width:auto}
.tool-card button,.ioc-group button{padding:.4rem .9rem;font-size:.82rem;font-weight:700;border-radius:8px;cursor:pointer;color:#fecaca;background:rgba(220,38,38,0.14);
  border:1px solid rgba(248,113,113,0.55);font-family:inherit}
.tool-card button:hover,.ioc-group button:hover{background:rgba(239,68,68,0.3);color:#fff}
.tool-card .btn-red{color:#fff;background:linear-gradient(135deg,#991b1b,#b91c1c 50%,#dc2626);border:0}
.tool-pre,.ioc-group pre{margin:.5rem 0 0;padding:.6rem .8rem;border-radius:8px;background:rgba(2,6,14,0.7);border:1px solid rgba(103,232,249,0.15);
  white-space:pre-wrap;word-break:break-all;font-size:.82rem;color:#cbd5e1;max-height:260px;overflow:auto}
.ioc-group{margin:.8rem 0}.ioc-group h4{margin:0 0 .3rem;color:#a5f3fc;font-size:.9rem;display:flex;gap:.6rem;align-items:center}
.repo-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:.9rem;margin-top:.8rem}
.repo-card{display:flex;flex-direction:column;gap:.5rem;padding:1rem 1.1rem;border-radius:14px;color:#dbe4f0;border:1px solid rgba(103,232,249,0.16);
  background:linear-gradient(160deg,rgba(14,24,46,0.85),rgba(6,12,24,0.85));transition:transform .18s,border-color .2s,box-shadow .25s}
.repo-card:hover{transform:translateY(-2px);border-color:rgba(248,113,113,0.6);box-shadow:0 10px 28px rgba(239,68,68,0.18);color:#fff}
.repo-top{display:flex;justify-content:space-between;align-items:center;gap:.5rem}
.repo-name{font-weight:700;color:#fecaca}
.repo-vis{font-size:.68rem;padding:1px 8px;border-radius:999px;border:1px solid rgba(148,163,184,0.4);color:#94a3b8}
.repo-card p{margin:0;font-size:.84rem;line-height:1.5;color:#b6c2d4;display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden}
.repo-topics{display:flex;flex-wrap:wrap;gap:.3rem}
.repo-topics span{font-size:.7rem;padding:1px 8px;border-radius:999px;color:#7dd3fc;background:rgba(56,189,248,0.12);border:1px solid rgba(56,189,248,0.3)}
.repo-meta{display:flex;gap:1rem;font-size:.75rem;color:#94a3b8;margin-top:auto}
.repo-meta .dot{display:inline-block;width:9px;height:9px;border-radius:50%;background:#3572a5;margin-right:.35rem}
html.easy .sugg li,html.easy .pal-box li{padding:.7rem 1rem}
#i18n-toast{position:fixed;left:1.2rem;bottom:1.2rem;z-index:90;padding:.55rem .95rem;border-radius:10px;font-size:.85rem;color:#fff;
  background:rgba(153,27,27,0.94);border:1px solid rgba(248,113,113,0.6);box-shadow:0 8px 24px rgba(0,0,0,0.5)}
#i18n-toast[hidden]{display:none}
/* utilidades del buscador */
.card[data-id]{position:relative}
.wstar{position:absolute;top:.6rem;right:.8rem;width:34px;height:34px;border-radius:50%;cursor:pointer;font-size:1.15rem;line-height:1;color:#fca5a5;
  background:rgba(8,16,32,0.7);border:1px solid rgba(248,113,113,0.45);font-family:inherit;padding:0}
.wstar:hover{background:rgba(239,68,68,0.28);color:#fff}
.wstar.on{color:#fcd34d;border-color:rgba(252,211,77,0.7);background:rgba(245,158,11,0.15)}
td .wstar,p .wstar{position:static;display:inline-block;vertical-align:middle}
.pivots{margin:.8rem 0;padding:.6rem .9rem;border-radius:12px;border:1px solid rgba(248,113,113,0.28);background:rgba(220,38,38,0.05)}
.pivots summary{cursor:pointer;color:#fecaca;font-size:.92rem;font-weight:600}
.pv-group{display:flex;flex-wrap:wrap;gap:.4rem .5rem;align-items:center;margin:.5rem 0}
.pv-group b{min-width:9.5rem;color:#a5f3fc;font-size:.8rem;text-transform:uppercase;letter-spacing:.4px}
.pv-group a{padding:.2rem .7rem;font-size:.8rem;border-radius:999px;border:1px solid rgba(103,232,249,0.3);color:#cbd5e1;background:rgba(8,16,32,0.6)}
.pv-group a:hover{border-color:rgba(248,113,113,0.7);color:#fff;background:rgba(239,68,68,0.2)}
.ioc-card{margin:.8rem 0;padding:.8rem 1.1rem;border-radius:14px;border:1px solid rgba(248,113,113,0.40);background:linear-gradient(135deg,rgba(220,38,38,0.10),rgba(9,17,32,0.6) 60%)}
.ioc-card h3{margin:.1rem 0 .6rem;border:0;color:#fecaca;font-size:1.05rem}
.ioc-card code{color:#a5f3fc;word-break:break-all}
.ioc-card p{margin:.4rem 0}
.cpbtn{padding:.2rem .7rem;font-size:.75rem;border-radius:8px;cursor:pointer;color:#fecaca;background:rgba(220,38,38,0.14);border:1px solid rgba(248,113,113,0.55);font-family:inherit}
.cpbtn:hover{background:rgba(239,68,68,0.3);color:#fff}
.c2flag{color:#fca5a5;font-weight:700}
#wtable textarea{width:100%;min-width:220px;box-sizing:border-box;padding:.4rem .6rem;font-size:.82rem;color:#e2e8f0;background:rgba(8,16,32,0.65);border:1px solid rgba(103,232,249,0.22);border-radius:8px;font-family:inherit}
#wtable select{padding:.35rem .5rem;font-size:.82rem;color:#e2e8f0;background:rgba(8,16,32,0.7);border:1px solid rgba(103,232,249,0.25);border-radius:8px}
.tag.rel{color:#fecaca;background:rgba(220,38,38,0.16);border-color:rgba(248,113,113,0.5)}
.metabox{margin:.6rem 0;padding:.6rem .9rem;border-radius:10px;border:1px solid rgba(103,232,249,0.25);background:rgba(14,116,144,0.10);font-size:.88rem;line-height:1.7}
.opshelp{margin:.4rem 0;font-size:.85rem;color:#cbd5e1}.opshelp summary{cursor:pointer;color:#a5f3fc}.opshelp code{color:#fda4af;background:rgba(239,68,68,0.10);padding:1px 6px;border-radius:5px}
#b-in{width:100%;box-sizing:border-box;padding:.6rem .8rem;font-size:.85rem;color:#e2e8f0;background:rgba(8,16,32,0.65);border:1px solid rgba(103,232,249,0.22);border-radius:8px;font-family:'SF Mono',Menlo,monospace}
.autotr .trad{padding:.4rem .9rem;font-size:.8rem;font-weight:700;color:#6ee7b7;background:rgba(52,211,153,0.12);
  border:1px solid rgba(52,211,153,0.45);border-radius:8px;cursor:pointer;font-family:inherit}
.autotr .trad:hover{background:rgba(52,211,153,0.25)}
/* --- v1.20.1: ancho amplio (aprovecha los laterales) --- */
main{max-width:min(1780px,95vw);padding:2.5rem clamp(1rem,2vw,2.5rem) 4rem}
header{padding-left:clamp(1rem,2vw,2.5rem);padding-right:clamp(1rem,2vw,2.5rem)}
.msg-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,560px),1fr));gap:.9rem;align-items:start;margin:.6rem 0}
.msg-grid .msg-card{margin:0}
.scan-card>p,section[id]>p.muted{max-width:130ch}
.gcharts{grid-template-columns:repeat(auto-fit,minmax(min(100%,380px),1fr))}
"""

WEB_JS = r"""
const OSINT_ECO = (localStorage.getItem('osint-eco') !== '0');
function toggleEco(){ localStorage.setItem('osint-eco', OSINT_ECO ? '0' : '1'); location.reload(); }
function _easyLabel(){ var b=document.getElementById('easy-btn'); if(b) b.textContent = document.documentElement.classList.contains('easy') ? 'Aa Lectura fácil: ON' : 'Aa Lectura fácil'; }
function toggleEasy(){
  var on=!document.documentElement.classList.contains('easy'); document.documentElement.classList.toggle('easy',on);
  try{localStorage.setItem('osint-easy', on?'1':'0');}catch(e){} _easyLabel();
}
(function(){ try{ if(localStorage.getItem('osint-easy')==='1') document.documentElement.classList.add('easy'); }catch(e){} _easyLabel(); })();
function escHtml(s){
  return String(s == null ? '' : s).replace(/[&<>"']/g, ch => (
    {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));
}
(function(){
  const canvas = document.getElementById('bg');
  if (!canvas || OSINT_ECO) return;
  const ctx = canvas.getContext('2d', { alpha: true });
  let W = 0, H = 0, DPR = Math.min(window.devicePixelRatio || 1, 2);
  let nodes = [];
  const PALETTE = [{r:34,g:211,b:238},{r:103,g:232,b:249},{r:167,g:139,b:250}];
  const RED = {r:248,g:113,b:113};
  function resize(){
    W = window.innerWidth; H = window.innerHeight;
    MAX_DIST = Math.max(150, Math.min(240, Math.floor(W / 8)));
    canvas.width = W * DPR; canvas.height = H * DPR;
    canvas.style.width = W + 'px'; canvas.style.height = H + 'px';
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    initNodes();
  }
  function initNodes(){
    const count = Math.max(40, Math.min(120, Math.floor((W*H)/20000)));
    nodes = [];
    for (let i = 0; i < count; i++){
      const color = Math.random() < 0.28 ? RED : PALETTE[Math.random() < 0.75 ? 0 : (Math.random() < 0.6 ? 1 : 2)];
      nodes.push({x:Math.random()*W,y:Math.random()*H,vx:(Math.random()-0.5)*0.28,
        vy:(Math.random()-0.5)*0.28,r:1.1+Math.random()*1.8,pulse:Math.random()*Math.PI*2,color,red:(color===RED)});
    }
  }
  let MAX_DIST = 165;
  function drawFrame(){
    if (document.hidden){ setTimeout(drawFrame, 800); return; }
    ctx.clearRect(0, 0, W, H);
    for (let i = 0; i < nodes.length; i++){
      const a = nodes[i];
      for (let j = i + 1; j < nodes.length; j++){
        const b = nodes[j];
        const dx = a.x - b.x, dy = a.y - b.y;
        const d2 = dx*dx + dy*dy;
        if (d2 > MAX_DIST*MAX_DIST) continue;
        const d = Math.sqrt(d2);
        const t = 1 - d/MAX_DIST;
        ctx.strokeStyle = (a.red || b.red) ? `rgba(248,113,113,${t*0.5})` : `rgba(103,232,249,${t*0.5})`;
        ctx.lineWidth = 0.6 + t*0.6;
        ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
      }
    }
    for (const n of nodes){
      n.x += n.vx; n.y += n.vy; n.pulse += 0.02;
      if (n.x < -20) n.x = W + 20; if (n.x > W + 20) n.x = -20;
      if (n.y < -20) n.y = H + 20; if (n.y > H + 20) n.y = -20;
      const pr = n.r * (1 + 0.35*Math.sin(n.pulse));
      const haloR = pr * 8;
      const grad = ctx.createRadialGradient(n.x, n.y, 0, n.x, n.y, haloR);
      grad.addColorStop(0, `rgba(${n.color.r},${n.color.g},${n.color.b},0.65)`);
      grad.addColorStop(0.4, `rgba(${n.color.r},${n.color.g},${n.color.b},0.18)`);
      grad.addColorStop(1, `rgba(${n.color.r},${n.color.g},${n.color.b},0)`);
      ctx.fillStyle = grad;
      ctx.beginPath(); ctx.arc(n.x, n.y, haloR, 0, Math.PI*2); ctx.fill();
      ctx.fillStyle = `rgba(230,255,255,${0.85 + 0.15*Math.sin(n.pulse)})`;
      ctx.beginPath(); ctx.arc(n.x, n.y, pr, 0, Math.PI*2); ctx.fill();
    }
    setTimeout(function(){ requestAnimationFrame(drawFrame); }, 50);
  }
  window.addEventListener('resize', resize, { passive: true });
  resize(); drawFrame();
})();

function _fitCanvas(canvas){
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  const W = canvas.clientWidth, H = canvas.clientHeight;
  canvas.width = W * dpr; canvas.height = H * dpr;
  const ctx = canvas.getContext('2d');
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  return { ctx, W, H };
}
function _roundRect(ctx, x, y, w, h, r){
  if (ctx.roundRect){ ctx.beginPath(); ctx.roundRect(x, y, w, h, r); return; }
  ctx.beginPath(); ctx.moveTo(x+r, y);
  ctx.lineTo(x+w-r, y); ctx.quadraticCurveTo(x+w, y, x+w, y+r);
  ctx.lineTo(x+w, y+h-r); ctx.quadraticCurveTo(x+w, y+h, x+w-r, y+h);
  ctx.lineTo(x+r, y+h); ctx.quadraticCurveTo(x, y+h, x, y+h-r);
  ctx.lineTo(x, y+r); ctx.quadraticCurveTo(x, y, x+r, y);
  ctx.closePath();
}
const THEME = {
  crime: { a: '#22d3ee', b: '#a78bfa', accent: '#67e8f9', text: '#a5f3fc' },
  cyber: { a: '#f59e0b', b: '#ef4444', accent: '#fcd34d', text: '#fcd34d' },
};
function drawTopEntities(canvas, data, theme){
  const T = THEME[theme] || THEME.crime;
  const { ctx, W, H } = _fitCanvas(canvas);
  ctx.clearRect(0, 0, W, H);
  const n = data.length;
  if (!n){ ctx.fillStyle = '#64748b'; ctx.font = '12px system-ui';
           ctx.textAlign = 'center'; ctx.fillText('Sin datos', W/2, H/2); return; }
  const rowH = H / n, barH = rowH * 0.55, pad = 6;
  const max = Math.max(...data.map(d => d.n)), rightSpace = 42;
  for (let i = 0; i < n; i++){
    const d = data[i];
    const y = i * rowH + (rowH - barH) / 2;
    const barW = (W - rightSpace - pad) * (d.n / max);
    const grad = ctx.createLinearGradient(0, 0, barW, 0);
    grad.addColorStop(0, T.a); grad.addColorStop(1, T.b);
    ctx.fillStyle = 'rgba(103,232,249,0.06)';
    _roundRect(ctx, 0, y, W - rightSpace - pad, barH, 4); ctx.fill();
    ctx.fillStyle = grad;
    _roundRect(ctx, 0, y, barW, barH, 4); ctx.fill();
    ctx.fillStyle = '#e2e8f0'; ctx.font = '11px system-ui';
    ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    const label = d.name.length > 22 ? d.name.slice(0, 21) + '…' : d.name;
    ctx.fillText(label, 8, y + barH / 2);
    ctx.fillStyle = '#7d8fa8'; ctx.font = 'bold 11px system-ui';
    ctx.textAlign = 'right'; ctx.fillText(d.n, W - 4, y + barH / 2);
  }
}
function drawDonut(canvas, data, theme){
  const T = THEME[theme] || THEME.crime;
  const { ctx, W, H } = _fitCanvas(canvas);
  ctx.clearRect(0, 0, W, H);
  const entries = Object.entries(data).filter(([k, v]) => v > 0);
  const total = entries.reduce((s, [, v]) => s + v, 0);
  if (!total){ ctx.fillStyle = '#64748b'; ctx.font = '12px system-ui';
    ctx.textAlign = 'center'; ctx.fillText('Sin datos', W/2, H/2); return; }
  const itemW = 84;
  const perRow = Math.max(1, Math.floor((W - 8) / itemW));
  const legRows = Math.ceil(entries.length / perRow);
  const legH = legRows * 13 + 4;
  const cx = W/2, cy = (H - legH)/2;
  const R = Math.min(W, H - legH)/2 - 8, r = R * 0.62;
  const palette = theme === 'cyber'
    ? ['#f59e0b','#ef4444','#fcd34d','#fb923c','#f87171','#fbbf24','#ea580c','#fca5a5']
    : ['#a78bfa','#38bdf8','#f472b6','#22d3ee','#facc15','#4ade80','#fb923c','#f87171'];
  const colors = { person:'#a78bfa', org:'#38bdf8', unknown:'#94a3b8', cyber:'#f59e0b', apt:'#ef4444', ransomware:'#ef4444',
    grupos:'#a78bfa', malware:'#fb923c', botnets:'#22d3ee', ddos:'#facc15', campanas:'#34d399', otros:'#94a3b8' };
  const KIND_LABEL = { grupos:'grupos/APT', ransomware:'ransomware', malware:'malware', botnets:'botnets', ddos:'ddos', campanas:'campañas', otros:'otros' };
  let start = -Math.PI/2, i = 0;
  for (const [k, v] of entries){
    const ang = v/total * Math.PI * 2;
    const col = colors[k] || palette[i % palette.length];
    ctx.beginPath();
    ctx.arc(cx, cy, R, start, start + ang);
    ctx.arc(cx, cy, r, start + ang, start, true);
    ctx.closePath();
    ctx.fillStyle = col; ctx.fill();
    ctx.strokeStyle = 'rgba(4,7,15,0.6)'; ctx.lineWidth = 2; ctx.stroke();
    start += ang; i++;
  }
  ctx.fillStyle = T.text; ctx.font = 'bold 20px system-ui';
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(total, cx, cy - 4);
  ctx.fillStyle = '#64748b'; ctx.font = '10px system-ui';
  ctx.fillText('total', cx, cy + 14);
  ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.font = '10px system-ui'; i = 0;
  for (const [k, v] of entries){
    const col = colors[k] || palette[i % palette.length];
    const row = Math.floor(i / perRow), colIdx = i % perRow;
    const lx = 8 + colIdx * itemW, ly = H - legH + 8 + row * 13;
    ctx.fillStyle = col;
    ctx.beginPath(); ctx.arc(lx + 4, ly, 4, 0, Math.PI*2); ctx.fill();
    ctx.fillStyle = '#a5b4d0';
    ctx.fillText(`${KIND_LABEL[k] || k} ${v}`, lx + 12, ly);
    i++;
  }
}
function drawSearchSpark(canvas, data, theme){
  const T = THEME[theme] || THEME.crime;
  const { ctx, W, H } = _fitCanvas(canvas);
  ctx.clearRect(0, 0, W, H);
  if (!data.length){ ctx.fillStyle = '#64748b'; ctx.font = '12px system-ui';
    ctx.textAlign = 'center'; ctx.fillText('Sin búsquedas aún', W/2, H/2); return; }
  const map = {};
  data.forEach(d => { map[d.d] = d.n; });
  const days = []; const today = new Date();
  for (let i = 13; i >= 0; i--){
    const dt = new Date(today); dt.setDate(today.getDate() - i);
    const key = dt.toISOString().slice(0, 10);
    days.push({ d: key, n: map[key] || 0 });
  }
  const max = Math.max(1, ...days.map(d => d.n));
  const padX = 12, padY = 24, n = days.length;
  const xs = days.map((_, i) => padX + i * (W - 2*padX) / (n - 1));
  const ys = days.map(d => H - padY - (d.n / max) * (H - 2*padY));
  const grad = ctx.createLinearGradient(0, 0, 0, H);
  grad.addColorStop(0, theme === 'cyber' ? 'rgba(245,158,11,0.35)' : 'rgba(34,211,238,0.35)');
  grad.addColorStop(1, 'rgba(34,211,238,0)');
  ctx.beginPath(); ctx.moveTo(xs[0], H - padY);
  for (let i = 0; i < n; i++) ctx.lineTo(xs[i], ys[i]);
  ctx.lineTo(xs[n-1], H - padY); ctx.closePath();
  ctx.fillStyle = grad; ctx.fill();
  ctx.beginPath();
  for (let i = 0; i < n; i++){
    if (i === 0) ctx.moveTo(xs[i], ys[i]); else ctx.lineTo(xs[i], ys[i]);
  }
  ctx.strokeStyle = T.accent; ctx.lineWidth = 2; ctx.stroke();
  ctx.fillStyle = T.text;
  for (let i = 0; i < n; i++){
    ctx.beginPath(); ctx.arc(xs[i], ys[i], 2.6, 0, Math.PI*2); ctx.fill();
  }
  ctx.fillStyle = '#64748b'; ctx.font = '10px system-ui';
  ctx.textAlign = 'left'; ctx.textBaseline = 'top';
  ctx.fillText('máx ' + max, 6, 4);
  ctx.textAlign = 'right'; ctx.fillText('14 días', W - 6, 4);
}
function drawSourceBars(canvas, data, theme){
  const T = THEME[theme] || THEME.crime;
  const { ctx, W, H } = _fitCanvas(canvas);
  ctx.clearRect(0, 0, W, H);
  const n = data.length;
  if (!n){ ctx.fillStyle = '#64748b'; ctx.font = '12px system-ui';
    ctx.textAlign = 'center'; ctx.fillText('Sin evidencias aún', W/2, H/2); return; }
  const max = Math.max(...data.map(d => d.n));
  const pad = 14, labelH = 16, gap = 4;
  const bw = (W - 2*pad - gap*(n-1)) / n;
  const bh = H - pad - labelH;
  for (let i = 0; i < n; i++){
    const d = data[i];
    const h = Math.max(2, (d.n / max) * bh);
    const x = pad + i * (bw + gap);
    const y = H - labelH - h;
    const grad = ctx.createLinearGradient(0, y, 0, H - labelH);
    grad.addColorStop(0, T.accent);
    grad.addColorStop(1, theme === 'cyber' ? 'rgba(239,68,68,0.6)' : 'rgba(167,139,250,0.6)');
    ctx.fillStyle = grad;
    _roundRect(ctx, x, y, bw, h, 3); ctx.fill();
    ctx.fillStyle = T.text; ctx.font = 'bold 9px system-ui';
    ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
    ctx.fillText(d.n, x + bw/2, y - 1);
    ctx.fillStyle = '#7d8fa8'; ctx.font = '9px system-ui';
    ctx.textBaseline = 'top';
    const lbl = d.source.length > 10 ? d.source.slice(0, 9) + '…' : d.source;
    ctx.fillText(lbl, x + bw/2, H - labelH + 2);
  }
}
function renderCharts(){
  const S = window.OSINT_STATS;
  if (!S) return;
  const theme = S.mode || 'crime';
  const c1 = document.getElementById('chart-top');
  const c2 = document.getElementById('chart-type');
  const c3 = document.getElementById('chart-search');
  const c4 = document.getElementById('chart-sources');
  if (c1) drawTopEntities(c1, S.tops || [], theme);
  if (c2) drawDonut(c2, (theme === 'cyber' && S.kinds && Object.keys(S.kinds).length) ? S.kinds : (S.types || {}), theme);
  if (c3) drawSearchSpark(c3, S.searches_by_day || [], theme);
  if (c4) drawSourceBars(c4, S.evidence_by_source || [], theme);
}
async function initWorldMap(){
  const container = document.getElementById('worldmap');
  if (!container) return;
  const empty = container.querySelector('.map-empty');
  let topojson, d3, world;
  try {
    const [topoMod, d3Mod] = await Promise.all([
      import('https://cdn.jsdelivr.net/npm/topojson-client@3/+esm'),
      import('https://cdn.jsdelivr.net/npm/d3-geo@3/+esm'),
    ]);
    topojson = topoMod.default || topoMod;
    d3 = d3Mod;
    const res = await fetch('https://cdn.jsdelivr.net/npm/world-atlas@2/countries-110m.json');
    world = await res.json();
  } catch (e) {
    if (empty) empty.textContent = 'No se pudo cargar el mapa: ' + e.message;
    return;
  }
  const featureCollection = topojson.feature(world, world.objects.countries);
  const features = featureCollection.features;
  const W = 1000, H = 520;
  const projection = d3.geoEquirectangular().fitExtent([[8, 8], [W-8, H-8]], featureCollection);
  const path = d3.geoPath(projection);
  function norm(s){ return (s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim(); }
  const NAME_TO_ISO = {
    'mexico':'mx','united states of america':'us','united states':'us','colombia':'co','venezuela':'ve',
    'brazil':'br','argentina':'ar','chile':'cl','peru':'pe','bolivia':'bo','ecuador':'ec',
    'spain':'es','italy':'it','france':'fr','germany':'de','netherlands':'nl','belgium':'be',
    'united kingdom':'gb','ireland':'ie','portugal':'pt','switzerland':'ch','austria':'at',
    'sweden':'se','norway':'no','denmark':'dk','poland':'pl','russia':'ru','ukraine':'ua',
    'turkey':'tr','greece':'gr','serbia':'rs','albania':'al','kosovo':'xk',
    'bosnia and herzegovina':'ba','bulgaria':'bg','romania':'ro','hungary':'hu','czechia':'cz',
    'morocco':'ma','algeria':'dz','tunisia':'tn','libya':'ly','egypt':'eg','nigeria':'ng',
    'ghana':'gh','senegal':'sn','mali':'ml','niger':'ne','chad':'td','sudan':'sd','ethiopia':'et',
    'kenya':'ke','somalia':'so','uganda':'ug','tanzania':'tz','democratic republic of the congo':'cd',
    'angola':'ao','south africa':'za','zimbabwe':'zw','mozambique':'mz','israel':'il',
    'palestine':'ps','lebanon':'lb','syria':'sy','jordan':'jo','iraq':'iq','iran':'ir',
    'saudi arabia':'sa','yemen':'ye','oman':'om','united arab emirates':'ae','qatar':'qa',
    'kuwait':'kw','afghanistan':'af','pakistan':'pk','india':'in','bangladesh':'bd',
    'myanmar':'mm','thailand':'th','vietnam':'vn','philippines':'ph','indonesia':'id',
    'malaysia':'my','singapore':'sg','china':'cn','japan':'jp','south korea':'kr',
    'north korea':'kp','taiwan':'tw','mongolia':'mn','kazakhstan':'kz','uzbekistan':'uz',
    'azerbaijan':'az','armenia':'am','georgia':'ge','australia':'au','new zealand':'nz',
    'canada':'ca','cuba':'cu','haiti':'ht','dominican republic':'do','guatemala':'gt',
    'honduras':'hn','el salvador':'sv','nicaragua':'ni','costa rica':'cr','panama':'pa',
    'belize':'bz','jamaica':'jm','trinidad and tobago':'tt',
  };
  const ALIAS = {
    'méxico':'mx','estados unidos':'us','usa':'us','eeuu':'us','brasil':'br','españa':'es',
    'italia':'it','francia':'fr','alemania':'de','países bajos':'nl','holanda':'nl',
    'bélgica':'be','reino unido':'gb','irlanda':'ie','suiza':'ch','suecia':'se',
    'noruega':'no','dinamarca':'dk','polonia':'pl','rusia':'ru','ucrania':'ua',
    'turquía':'tr','grecia':'gr','serbia':'rs','albania':'al','bosnia':'ba','bulgaria':'bg',
    'rumania':'ro','hungría':'hu','marruecos':'ma','argelia':'dz','túnez':'tn','libia':'ly',
    'egipto':'eg','nigeria':'ng','kenia':'ke','sudáfrica':'za','israel':'il','palestina':'ps',
    'líbano':'lb','siria':'sy','jordania':'jo','irak':'iq','irán':'ir','arabia saudí':'sa',
    'emiratos árabes unidos':'ae','afganistán':'af','pakistán':'pk','india':'in',
    'bangladés':'bd','tailandia':'th','filipinas':'ph','malasia':'my','singapur':'sg',
    'japón':'jp','corea del sur':'kr','corea del norte':'kp','taiwán':'tw','kazajistán':'kz',
    'uzbekistán':'uz','nueva zelanda':'nz','canadá':'ca','república dominicana':'do',
    'nicaragua':'ni','panamá':'pa',
  };
  const RESOLVE = {};
  for (const k in NAME_TO_ISO) RESOLVE[norm(k)] = NAME_TO_ISO[k];
  for (const k in ALIAS) RESOLVE[norm(k)] = ALIAS[k];
  function countryToIso(name){
    if (!name) return null;
    const n = norm(name);
    if (RESOLVE[n]) return RESOLVE[n];
    for (const k in RESOLVE) if (n === k) return RESOLVE[k];
    for (const k in RESOLVE){
      if (n.length > 3 && k.length > 3 && (n.includes(k) || k.includes(n))) return RESOLVE[k];
    }
    return null;
  }
  const stats = window.OSINT_STATS || {};
  const countryData = stats.countries || [];
  const isoCount = {};
  for (const c of countryData){
    const iso = countryToIso(c.country);
    if (iso) isoCount[iso] = (isoCount[iso] || 0) + c.n;
  }
  const svgParts = [`<svg viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMid meet">`];
  svgParts.push(`<defs><linearGradient id="hlgrad" x1="0%" y1="0%" x2="0%" y2="100%">
    <stop offset="0%" stop-color="#67e8f9"/><stop offset="100%" stop-color="#0891b2"/></linearGradient></defs>`);
  svgParts.push(`<rect width="${W}" height="${H}" fill="#0a1a2e"/>`);
  const graticule = d3.geoGraticule().step([30, 30]);
  svgParts.push(`<path d="${path(graticule())}" fill="none" stroke="rgba(103,232,249,0.10)" stroke-width="0.5"/>`);
  const equator = { type: "LineString", coordinates: [[-180,0],[180,0]] };
  svgParts.push(`<path d="${path(equator)}" fill="none" stroke="rgba(103,232,249,0.22)" stroke-width="0.7" stroke-dasharray="4 6"/>`);
  const sorted = [...features].sort((a, b) => {
    const na = (isoCount[countryToIso(a.properties && a.properties.name)] || 0);
    const nb = (isoCount[countryToIso(b.properties && b.properties.name)] || 0);
    return na - nb;
  });
  for (const f of sorted){
    const d = path(f);
    if (!d) continue;
    const iso = countryToIso(f.properties && f.properties.name);
    const n = iso ? (isoCount[iso] || 0) : 0;
    const cls = n > 0 ? 'country highlight' : 'country';
    const title = escHtml((f.properties && f.properties.name) || '');
    const label = n > 0 ? `${title} — ${n} entidades` : title;
    svgParts.push(`<path d="${d}" class="${cls}" data-iso="${iso||''}" data-n="${n}" data-name="${title}"><title>${label}</title></path>`);
  }
  svgParts.push('</svg>');
  container.insertAdjacentHTML('beforeend', svgParts.join(''));
  if (empty) empty.remove();
  const svg = container.querySelector('svg');
  let scale = 1, tx = 0, ty = 0;
  function applyTransform(){
    svg.style.transform = `translate(${tx}px, ${ty}px) scale(${scale})`;
    svg.style.transformOrigin = 'center center';
  }
  document.getElementById('map-zoom-in')?.addEventListener('click', () => { scale = Math.min(8, scale * 1.3); applyTransform(); });
  document.getElementById('map-zoom-out')?.addEventListener('click', () => { scale = Math.max(0.5, scale / 1.3); applyTransform(); });
  document.getElementById('map-reset')?.addEventListener('click', () => { scale = 1; tx = 0; ty = 0; applyTransform(); });
  container.addEventListener('wheel', ev => {
    if (!ev.ctrlKey && Math.abs(ev.deltaY) < 20) return;
    ev.preventDefault();
    const factor = ev.deltaY < 0 ? 1.15 : 1/1.15;
    scale = Math.max(0.5, Math.min(8, scale * factor));
    applyTransform();
  }, { passive: false });
  let dragging = false, startX = 0, startY = 0, baseTx = 0, baseTy = 0;
  svg.addEventListener('mousedown', ev => {
    dragging = true; svg.classList.add('dragging');
    startX = ev.clientX; startY = ev.clientY;
    baseTx = tx; baseTy = ty;
  });
  window.addEventListener('mousemove', ev => {
    if (!dragging) return;
    tx = baseTx + (ev.clientX - startX);
    ty = baseTy + (ev.clientY - startY);
    applyTransform();
  });
  window.addEventListener('mouseup', () => { dragging = false; svg.classList.remove('dragging'); });
  document.getElementById('map-filter')?.addEventListener('click', (e) => {
    container.classList.toggle('filter-on'); e.target.classList.toggle('active');
  });
  document.getElementById('map-mode')?.addEventListener('click', (e) => {
    container.classList.toggle('light-mode'); e.target.classList.toggle('active');
  });
  document.getElementById('map-export')?.addEventListener('click', () => {
    const clone = svg.cloneNode(true);
    clone.setAttribute('xmlns', 'http://www.w3.org/2000/svg');
    clone.style.transform = '';
    const blob = new Blob([clone.outerHTML], { type: 'image/svg+xml' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'osint_mapa_' + new Date().toISOString().slice(0,10) + '.svg';
    a.click(); URL.revokeObjectURL(a.href);
  });
  const tip = document.createElement('div');
  tip.className = 'map-tooltip';
  container.appendChild(tip);
  container.querySelectorAll('path[data-name]').forEach(p => {
    p.addEventListener('mousemove', ev => {
      const n = p.getAttribute('data-n');
      const name = p.getAttribute('data-name');
      if (!name) return;
      tip.textContent = n && n !== '0' ? `${name} · ${n} entidades` : name;
      tip.classList.add('show');
      const rect = container.getBoundingClientRect();
      tip.style.left = (ev.clientX - rect.left + 12) + 'px';
      tip.style.top = (ev.clientY - rect.top + 12) + 'px';
    });
    p.addEventListener('mouseleave', () => tip.classList.remove('show'));
  });
  const legend = document.getElementById('map-legend');
  if (legend){
    if (countryData.length === 0){
      legend.innerHTML = '<span>Aún no hay países en tu base. Busca algo y se irá rellenando.</span>';
    } else {
      const top = countryData.slice(0, 8);
      legend.innerHTML = top.map(c =>
        `<span><span class="dot"></span>${escHtml(c.country)} <b>· ${Number(c.n) || 0}</b></span>`
      ).join('');
    }
  }
}
const _TradCache = new Map();
const _TradLangs = { target: localStorage.getItem('osint-lang') || 'es' };
function setLang(lang){
  _TradLangs.target = lang;
  localStorage.setItem('osint-lang', lang);
  document.querySelectorAll('.lang-switch button').forEach(b => {
    b.classList.toggle('active', b.dataset.lang === lang);
  });
}
function detectLang(text){
  if (!text) return '?';
  const t = text.toLowerCase();
  const rules = [
    ['es', /\b(el|la|los|las|de|del|que|con|por|para|sobre|una|un|es|son|está|están)\b/g],
    ['en', /\b(the|of|and|with|for|from|that|this|is|are|was|were|has|have)\b/g],
    ['pt', /\b(do|da|dos|das|não|uma|com|para|por|está|são|foi|ser)\b/g],
    ['fr', /\b(le|la|les|des|du|avec|pour|dans|est|sont|une|un)\b/g],
    ['it', /\b(il|lo|la|gli|le|del|della|con|per|che|sono|una|un)\b/g],
  ];
  let best = '?', bestScore = 0;
  for (const [lang, re] of rules){
    const m = (t.match(re) || []).length;
    if (m > bestScore){ bestScore = m; best = lang; }
  }
  return best;
}
async function _translateGoogle(text, from, to){
  const url = 'https://translate.googleapis.com/translate_a/single'
    + '?client=gtx&sl=' + encodeURIComponent(from)
    + '&tl=' + encodeURIComponent(to)
    + '&dt=t&q=' + encodeURIComponent(text);
  const res = await fetch(url);
  if (!res.ok) throw new Error('gt ' + res.status);
  const data = await res.json();
  if (!Array.isArray(data) || !Array.isArray(data[0])) throw new Error('gt bad');
  return data[0].map(seg => seg[0]).filter(Boolean).join('');
}
async function _translateMyMemory(text, from, to){
  const url = 'https://api.mymemory.translated.net/get?q='
    + encodeURIComponent(text)
    + '&langpair=' + encodeURIComponent(from + '|' + to);
  const res = await fetch(url);
  if (!res.ok) throw new Error('mm ' + res.status);
  const data = await res.json();
  const t = data && data.responseData && data.responseData.translatedText;
  if (!t) throw new Error('mm empty');
  return t;
}
function _chunkText(text, size){
  const parts = String(text).split(/(?<=[.!?])\s+|\n+/); const out = []; let cur = '';
  for (let p of parts){
    p = p.trim(); if (!p) continue;
    while (p.length > size){ if (cur){ out.push(cur); cur = ''; } out.push(p.slice(0, size)); p = p.slice(size); }
    if (cur && cur.length + p.length + 1 > size){ out.push(cur); cur = ''; }
    cur = cur ? (cur + ' ' + p) : p;
  }
  if (cur) out.push(cur);
  return out;
}
async function _trServer(items, target, kind){
  const body = new URLSearchParams(); body.set('lang', target); body.set('items', JSON.stringify(items)); body.set('tok', (typeof _TOK !== 'undefined' ? _TOK : '')); if (kind) body.set('kind', kind);
  const r = await fetch('/api/tr', {method: 'POST', body: body});
  const d = await r.json();
  if (d.error) throw new Error(d.error);
  return d.out;
}
async function traducirTexto(text, target){
  if (!text || !text.trim()) return text;
  const key = target + '|' + text;
  if (_TradCache.has(key)) return _TradCache.get(key);
  try {
    const o = await _trServer([text], target, 'msg');
    if (o && o[0]) { _TradCache.set(key, o[0]); return o[0]; }
  } catch(e){}
  return _traducirDirecto(text, target);          // respaldo: directo desde el navegador
}
async function _traducirDirecto(text, target){
  if (!text || !text.trim()) return text;
  const key = target + '|' + text;
  if (_TradCache.has(key)) return _TradCache.get(key);
  const from = detectLang(text);
  if (from === target) return text;
  const fromFinal = from === '?' ? 'auto' : from;
  const outs = [];
  for (const piece of _chunkText(text, 1200)){
    let o = null;
    try { o = await _translateGoogle(piece, fromFinal, target); }
    catch(e){
      try {
        const acc = [];
        for (const sub of _chunkText(piece, 450)) acc.push(await _translateMyMemory(sub, fromFinal === 'auto' ? 'en' : fromFinal, target));
        o = acc.join(' ');
      } catch(e2){ o = null; }
    }
    if (!o) throw new Error('no se pudo traducir');
    outs.push(o);
  }
  const out = outs.join('\n');
  _TradCache.set(key, out);
  return out;
}
function _tradConsent(){
  try { localStorage.setItem('osint-trad-ok', '1'); } catch(e){}
  return true;          // v1.21: traducción automática por defecto (aviso visible en la barra de traducción)
}
async function traducirBloque(btn){
  if (btn.classList.contains('loading') || btn.classList.contains('done')) return;
  const block = btn.closest('.srcblock');
  if (!block) return;
  if (!_tradConsent()) return;
  const target = _TradLangs.target;
  const titleEl = block.querySelector('.t');
  const snippetEl = block.querySelector('.s');
  btn.classList.add('loading'); btn.textContent = '…';
  const origTitle = titleEl ? Array.from(titleEl.childNodes)
    .filter(n => n.nodeType === 3).map(n => n.textContent).join('') : '';
  const origSnippet = snippetEl ? snippetEl.textContent : '';
  try {
    const [tTitle, tSnip] = await Promise.all([
      origTitle ? traducirTexto(origTitle, target) : Promise.resolve(''),
      origSnippet ? traducirTexto(origSnippet, target) : Promise.resolve(''),
    ]);
    const lbl = `<span class="lbl">🌐 ${escHtml(target.toUpperCase())}</span>`;
    if (titleEl && tTitle){
      const holder = document.createElement('span');
      holder.className = 'translated';
      holder.innerHTML = lbl + escHtml(tTitle);
      titleEl.parentNode.insertBefore(holder, titleEl.nextSibling);
    }
    if (snippetEl && tSnip){
      const holder = document.createElement('span');
      holder.className = 'translated';
      holder.innerHTML = lbl + escHtml(tSnip);
      snippetEl.parentNode.insertBefore(holder, snippetEl.nextSibling);
    }
    btn.classList.remove('loading'); btn.classList.add('done');
    btn.textContent = '✓ traducido';
  } catch(e){
    btn.classList.remove('loading');
    btn.textContent = '⚠ error';
    setTimeout(() => { btn.textContent = '🌐 Traducir'; }, 2500);
  }
}
function initTranslateButtons(){
  document.querySelectorAll('.srcblock').forEach(block => {
    const t = block.querySelector('.t');
    if (!t) return;
    const txt = t.textContent || '';
    if (detectLang(txt) === _TradLangs.target) return;
    if (block.querySelector('.trad')) return;
    const btn = document.createElement('button');
    btn.className = 'trad';
    btn.textContent = '🌐 Traducir';
    btn.title = 'Envía el texto a Google Translate / MyMemory';
    btn.type = 'button';
    btn.addEventListener('click', () => traducirBloque(btn));
    t.appendChild(btn);
  });
}
document.addEventListener('DOMContentLoaded', function(){
  const form = document.querySelector('.searchbar');
  if (form){
    form.addEventListener('submit', function(){
      form.classList.add('busy');
      const btn = form.querySelector('button');
      if (btn) btn.textContent = 'Buscando';
    });
  }
  if (OSINT_ECO) document.body.classList.add('eco');
  var eb = document.getElementById('eco-btn'); if (eb) eb.textContent = OSINT_ECO ? '⚡ Ahorro: ON' : '⚡ Ahorro: OFF';
  renderCharts();
  initWorldMap();
  document.querySelectorAll('.lang-switch button').forEach(b => {
    b.addEventListener('click', () => setLang(b.dataset.lang));
    b.classList.toggle('active', b.dataset.lang === _TradLangs.target);
  });
  initTranslateButtons();
  window.addEventListener('resize', () => {
    clearTimeout(window.__osintResize);
    window.__osintResize = setTimeout(renderCharts, 150);
  });
});
"""

def web_page(title, body, extra_tail="", mode=None):
    crime_cls = ' class="active-crime"' if mode == MODE_CRIME else ""
    cyber_cls = ' class="active-cyber"' if mode == MODE_CYBER else ""
    hist_cls = ""
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#050b18">
<meta name="referrer" content="no-referrer">
<title>{html.escape(title)} · {APP_NAME}</title>
<style>{WEB_CSS}</style></head><body>
<canvas id="bg"></canvas><div id="bg-overlay"></div>
<header>
  <h1>🛡️ OSINT CRIMEN + CYBER</h1>
  <span class="ver">v{APP_VERSION}</span>
  <span style="flex:1"></span>
  <div class="mode-switch" title="Modo de investigación">
    <button data-mode="crime"{crime_cls} onclick="location.href='/?mode=crime'">CRIME</button>
    <button data-mode="cyber"{cyber_cls} onclick="location.href='/?mode=cyber'">CYBER</button>
  </div>
  <div class="lang-switch" style="margin-left:.6rem" title="Idioma de traducción">
    <button data-lang="es">ES</button>
    <button data-lang="en">EN</button>
    <button data-lang="pt">PT</button>
  </div>
  <a href="/telegram" class="muted" style="margin-left:1rem">Telegram</a>
  <button type="button" id="eco-btn" class="eco-btn" onclick="toggleEco()" title="Modo ahorro: sin animaciones ni desenfoques (menos CPU y calor)">⚡ Ahorro</button>
  <button type="button" id="easy-btn" class="eco-btn" onclick="toggleEasy()" title="Lectura fácil: letra más grande y espaciada, sin fondo en movimiento y con más contraste (ayuda con dislexia y TDAH)">Aa Lectura fácil</button>
  <a href="/historial" class="muted" style="margin-left:.6rem">Historial</a>
  <a href="/fuentes" class="muted" style="margin-left:.6rem">Fuentes</a>
  <a href="/herramientas" class="muted" style="margin-left:.6rem">Herramientas</a>
  <a href="/seguimiento" class="muted" style="margin-left:.6rem">⭐ Seguimiento</a>
</header>
<main>{_take_flash()}{body}</main>
<footer>{APP_NAME} · datos públicos con URL de origen · uso privado</footer>
<script>var _TOK={json.dumps(PANEL_TOKEN)};</script><script>{WEB_JS}</script>{_BROWSER_JS}{extra_tail}</body></html>"""

def web_stats_data(mode=MODE_CRIME):
    c = db_connect()
    tops = [dict(r) for r in c.execute("""SELECT e.name AS name, e.type AS type,
        (SELECT COUNT(*) FROM evidence WHERE entity_id=e.id) AS n
        FROM entities e WHERE e.category=? ORDER BY n DESC LIMIT 8""", (mode,)).fetchall()]
    types = {r["type"]: r["n"] for r in c.execute(
        "SELECT type, COUNT(*) AS n FROM entities WHERE category=? GROUP BY type", (mode,)).fetchall()}
    searches_by_day = [dict(r) for r in c.execute("""SELECT substr(ran_at,1,10) AS d, COUNT(*) AS n
        FROM searches WHERE category=? GROUP BY d ORDER BY d DESC LIMIT 30""", (mode,)).fetchall()]
    evidence_by_source = [dict(r) for r in c.execute("""SELECT source, COUNT(*) AS n FROM evidence
        WHERE category=? GROUP BY source ORDER BY n DESC LIMIT 12""", (mode,)).fetchall()]
    recent_searches = [dict(r) for r in c.execute("""SELECT id, query, ran_at, n_results FROM searches
        WHERE category=? ORDER BY id DESC LIMIT 10""", (mode,)).fetchall()]
    countries = [dict(r) for r in c.execute("""SELECT country, COUNT(*) AS n FROM entities
        WHERE category=? AND country IS NOT NULL AND TRIM(country) != ''
        GROUP BY country ORDER BY n DESC LIMIT 60""", (mode,)).fetchall()]
    c.close()
    kinds = cyber_kinds_distribution() if mode == MODE_CYBER else {}
    return {"tops": tops, "types": types, "searches_by_day": searches_by_day,
            "evidence_by_source": evidence_by_source, "recent_searches": recent_searches,
            "countries": countries, "mode": mode, "kinds": kinds}

def _json_for_script(obj):
    return (json.dumps(obj, ensure_ascii=False)
            .replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
            .replace("\u2028", "\\u2028").replace("\u2029", "\\u2029"))

_GH_REPOS = [
    ("Threat_Jarvis_X", "Asistente de voz que corre íntegramente en tu máquina, pensado para analistas de Threat Intelligence y OSINT: consulta CVEs, IOCs, MITRE…", "Python", "Otra licencia", ["automation", "osint", "analitycs", "asistente-ia"]),
    ("OsintCrimeCiberX", "OSINT Crimen + Cyber: herramienta de línea de comandos y panel web para analistas, investigadores y periodistas que consolidan información pública sobre crimen organizado y ciberataques.", "Python", "AGPL-3.0", ["osint", "crime-analysis", "crime-statistics"]),
    ("Diabolic_Europe", "Monitor OSINT de Europa: crimen, conflictos callejeros, cibercrimen y amenazas híbridas. 70+ fuentes públicas, puntuación de confianza, alarmas y mapa 2D. Python · Flask.", "Python", "GPL-3.0", ["osint", "cybercrime", "monitoring-tool", "analitycs"]),
    ("Lyra_Osint", "Herramienta OSINT para consultar información pública de teléfonos, emails, IPs y usernames en +300 plataformas. Incluye análisis de riesgo VoIP, scraping de Truecaller y búsqueda en Telegram.", "Python", "MIT", ["osint", "scraping", "voip", "linux"]),
    ("GEWOM", "Monitor OSINT de alerta temprana global: agrega alertas de misiles, drones, ataques, sismos/explosiones, comunicados oficiales y prensa de guerra desde más de 20 fuentes públicas.", "Python", "MIT", ["conflict-analysis", "prensa", "osintwarmap"]),
    ("Nexus_Osint_X", "NEXUS OSINT · Command Center v3.1: radar OSINT autohospedado con más de 330 entradas de fuentes públicas (RSS, APIs, listas de IPs, canales públicos de Telegram) y globo 3D con deck.gl.", "Python", "AGPL-3.0", ["cli", "osint", "nexus", "cti"]),
    ("Nebula_AntiScan2", "NEBULA ANTISCAN v2.0 · demo pública de detección de escaneos agresivos, IPs de Killnet y botnets. 73 fuentes OSINT + 80 feeds de inteligencia, dashboard con mapa y gráficos.", "Python", "GPL-3.0", ["threat-hunting", "botnet-detection", "threat-intelligence", "ip-reputation"]),
    ("diabolic_france_v3", "DIABOLIC FRANCE · plataforma OSINT de ayuda social. 4 idiomas (ES/FR/IT/IN). Monitorización y análisis de crimen.", "Python", "", ["osint", "crime", "monitoring"]),
    ("Condor2026", "🦅 Perfil: Cybersecurity Analyst · Incident Response Analyst · Cybersecurity Investigator · Osinter.", "", "", ["linux", "crime", "analyst", "parrot-os", "osinter", "cybersecurity-projects"]),
]

def _repos_html():
    out = []
    for name, desc, lang, lic, topics in _GH_REPOS:
        meta = ""
        if lang: meta += '<span><i class="dot"></i>' + html.escape(lang) + '</span>'
        if lic: meta += '<span>⚖️ ' + html.escape(lic) + '</span>'
        out.append('<a class="repo-card" href="https://github.com/Condor2026/' + html.escape(name, quote=True) + '" target="_blank" rel="noopener noreferrer nofollow">'
                   '<div class="repo-top"><span class="repo-name">' + ('👤 ' if name == "Condor2026" else '📦 ') + html.escape(name) + '</span><span class="repo-vis">Public</span></div>'
                   '<p>' + html.escape(desc) + '</p><div class="repo-topics">' + "".join('<span>' + html.escape(t) + '</span>' for t in topics) + '</div>'
                   + ('<div class="repo-meta">' + meta + '</div>' if meta else '') + '</a>')
    return "".join(out)

_TOOLS_HTML = r"""
<h2 class="toolsh">🧰 Herramientas del analista</h2>
<p class="muted">Todo se ejecuta en tu navegador: lo que pegas aquí no sale de tu equipo ni se guarda.</p>
<div class="tools-grid">
 <section class="tool-card wide" id="t-ioc"><h3>🧬 Extractor de IOCs</h3>
  <textarea id="ioc-in" rows="6" placeholder="Pega un informe, un correo o un volcado de texto…" spellcheck="false"></textarea>
  <div class="tool-row">
   <label><input type="checkbox" id="ioc-refang" checked> entender «defanged» (hxxp, [.], (at))</label>
   <label><input type="checkbox" id="ioc-priv"> incluir IPs privadas</label>
   <label><input type="checkbox" id="ioc-show" checked> mostrar con defang (seguro para pegar)</label>
   <button type="button" class="btn-red" id="ioc-run">Extraer</button><button type="button" id="ioc-clear">Limpiar</button>
  </div>
  <div id="ioc-sum" class="muted"></div><div id="ioc-out"></div>
  <div class="tool-row" id="ioc-exp" hidden>⬇ <button type="button" data-x="json">JSON</button><button type="button" data-x="csv">CSV</button><button type="button" data-x="txt">TXT</button></div>
 </section>
 <section class="tool-card" id="t-def"><h3>🛡️ Defang / Refang</h3>
  <textarea id="def-in" rows="4" placeholder="http://malo.ejemplo.com/ruta  ·  hxxp://malo[.]ejemplo[.]com" spellcheck="false"></textarea>
  <div class="tool-row"><button type="button" id="def-d">Defang</button><button type="button" id="def-r">Refang</button><button type="button" data-copy="def-out">Copiar</button></div>
  <textarea id="def-out" rows="4" readonly></textarea></section>
 <section class="tool-card" id="t-dec"><h3>🔓 Decodificador</h3>
  <textarea id="dec-in" rows="4" placeholder="aHR0cDovL2V4YW1wbGUuY29t  ·  68656c6c6f  ·  %68%65%6c%6c%6f" spellcheck="false"></textarea>
  <div class="tool-row"><select id="dec-mode"><option value="auto">Auto (Base64, Hex, URL)</option><option value="b64">Base64 / Base64URL</option><option value="hex">Hex</option><option value="url">URL (%XX)</option><option value="rot13">ROT13</option></select>
   <button type="button" id="dec-go">Decodificar</button>
   <select id="enc-mode"><option value="b64">→ Base64</option><option value="hex">→ Hex</option><option value="url">→ URL</option></select><button type="button" id="enc-go">Codificar</button></div>
  <textarea id="dec-out" rows="5" readonly></textarea></section>
 <section class="tool-card" id="t-time"><h3>🕒 Fechas y epoch</h3>
  <input id="time-in" placeholder="1700000000  ·  1700000000000  ·  2026-12-19T10:00:00Z" spellcheck="false">
  <div class="tool-row"><button type="button" id="time-go">Convertir</button><button type="button" id="time-now">Ahora</button></div><pre id="time-out" class="tool-pre"></pre></section>
 <section class="tool-card" id="t-hash"><h3>#️⃣ Identificar hash</h3>
  <input id="hash-in" placeholder="d41d8cd98f00b204e9800998ecf8427e" spellcheck="false"><pre id="hash-out" class="tool-pre"></pre></section>
 <section class="tool-card" id="t-ip"><h3>🌐 IP / CIDR</h3>
  <input id="ip-in" placeholder="203.0.113.7  ·  10.0.0.0/8  ·  2001:db8::1" spellcheck="false"><pre id="ip-out" class="tool-pre"></pre></section>
</div>
"""

_TOOLS_JS = r"""<script>
(function(){
 function $(id){return document.getElementById(id);}
 function copy(t){ if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).catch(function(){});} else {var a=document.createElement('textarea'); a.value=t; document.body.appendChild(a); a.select(); try{document.execCommand('copy');}catch(e){} a.remove();} }
 [].forEach.call(document.querySelectorAll('[data-copy]'),function(b){b.addEventListener('click',function(){copy($(b.dataset.copy).value); var o=b.textContent; b.textContent='✓ Copiado'; setTimeout(function(){b.textContent=o;},1200);});});
 function refang(s){return s.replace(/hxxp/gi,'http').replace(/\[\.\]|\(\.\)|\{\.\}|\[dot\]|\(dot\)/gi,'.').replace(/\[:\]/g,':').replace(/\[@\]|\(at\)|\[at\]/gi,'@').replace(/\[\/\]/g,'/');}
 function defang(s){return s.replace(/http/gi,function(m){return m[0]==='H'?'Hxxp':'hxxp';}).replace(/\./g,'[.]').replace(/@/g,'[@]');}
 /* ---- extractor ---- */
 var EXT=['exe','dll','pdf','doc','docx','xls','xlsx','ppt','pptx','png','jpg','jpeg','gif','svg','txt','zip','rar','7z','gz','tar','js','py','json','html','htm','php','css','sh','bat','log','csv','tmp','bin','ps1','vbs','lnk','iso','msi','apk','jar','md','xml','yml','yaml','ini','cfg','sys','dat','db','so','cpp','pyc','class','rtf','eml','msg','pcap'];
 function isPriv(ip){var p=ip.split('.').map(Number); return p[0]===10||p[0]===127||p[0]===0||(p[0]===172&&p[1]>=16&&p[1]<=31)||(p[0]===192&&p[1]===168)||(p[0]===169&&p[1]===254);}
 var RES={};
 function extract(){
  var t=$('ioc-in').value; if($('ioc-refang').checked) t=refang(t);
  var urls=t.match(/\bhttps?:\/\/[^\s<>"'\)\]]+/gi)||[]; var t2=t;
  urls.forEach(function(u){t2=t2.split(u).join(' ');});
  var mails=t2.match(/\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b/gi)||[]; mails.forEach(function(m){t2=t2.split(m).join(' ');});
  var ips=(t.match(/\b(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b/g)||[]).filter(function(ip){return $('ioc-priv').checked||!isPriv(ip);});
  var doms=(t2.match(/\b(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,24}\b/gi)||[]).map(function(d){return d.toLowerCase();}).filter(function(d){var e=d.split('.').pop(); return EXT.indexOf(e)<0 && !/^\d+(\.\d+)+$/.test(d);});
  urls.forEach(function(u){try{var h=new URL(u).hostname.toLowerCase(); if(!/^[\d.]+$/.test(h)) doms.push(h);}catch(e){}});
  var low=t.toLowerCase();
  RES={ips:ips,urls:urls.map(function(u){return u.replace(/[.,;:]+$/,'');}),dominios:doms,emails:mails.map(function(m){return m.toLowerCase();}),
   md5:low.match(/(?<![a-f0-9])[a-f0-9]{32}(?![a-f0-9])/g)||[],sha1:low.match(/(?<![a-f0-9])[a-f0-9]{40}(?![a-f0-9])/g)||[],sha256:low.match(/(?<![a-f0-9])[a-f0-9]{64}(?![a-f0-9])/g)||[],
   cve:(t.match(/\bCVE-\d{4}-\d{4,7}\b/gi)||[]).map(function(c){return c.toUpperCase();})};
  var tot=0; Object.keys(RES).forEach(function(k){RES[k]=RES[k].filter(function(v,i,a){return a.indexOf(v)===i;}); tot+=RES[k].length;});
  render(tot);
 }
 function shown(k,v){ if(!$('ioc-show').checked) return v; return (k==='ips'||k==='urls'||k==='dominios'||k==='emails')?defang(v):v; }
 function render(tot){
  var out=$('ioc-out'); out.innerHTML=''; $('ioc-sum').textContent=tot?('Encontrados '+tot+' indicadores únicos.'):'No se encontró ningún indicador.'; $('ioc-exp').hidden=!tot;
  Object.keys(RES).forEach(function(k){ if(!RES[k].length) return;
   var g=document.createElement('div'); g.className='ioc-group'; var h=document.createElement('h4'); h.textContent=k+' ('+RES[k].length+') ';
   var b=document.createElement('button'); b.type='button'; b.textContent='Copiar'; var pre=document.createElement('pre'); pre.textContent=RES[k].map(function(v){return shown(k,v);}).join('\n');
   b.addEventListener('click',function(){copy(pre.textContent); b.textContent='✓'; setTimeout(function(){b.textContent='Copiar';},1000);});
   h.appendChild(b); g.appendChild(h); g.appendChild(pre); out.appendChild(g); });
 }
 function dl(name,mime,text){var a=document.createElement('a'); a.href=URL.createObjectURL(new Blob([text],{type:mime})); a.download=name; document.body.appendChild(a); a.click(); a.remove();}
 $('ioc-run').addEventListener('click',extract);
 $('ioc-show').addEventListener('change',function(){if(Object.keys(RES).length){var tot=0; Object.keys(RES).forEach(function(k){tot+=RES[k].length;}); render(tot);}});
 $('ioc-clear').addEventListener('click',function(){$('ioc-in').value=''; RES={}; render(0); $('ioc-sum').textContent='';});
 [].forEach.call(document.querySelectorAll('#ioc-exp [data-x]'),function(b){b.addEventListener('click',function(){
  var x=b.dataset.x;
  if(x==='json') dl('iocs.json','application/json',JSON.stringify(RES,null,1));
  else if(x==='csv'){var rows=['tipo,valor']; Object.keys(RES).forEach(function(k){RES[k].forEach(function(v){rows.push(k+',"'+shown(k,v).replace(/"/g,'""')+'"');});}); dl('iocs.csv','text/csv',rows.join('\n'));}
  else dl('iocs.txt','text/plain',Object.keys(RES).map(function(k){return RES[k].map(function(v){return shown(k,v);}).join('\n');}).filter(Boolean).join('\n'));});});
 /* ---- defang ---- */
 $('def-d').addEventListener('click',function(){$('def-out').value=defang($('def-in').value);});
 $('def-r').addEventListener('click',function(){$('def-out').value=refang($('def-in').value);});
 /* ---- decodificador ---- */
 function b64dec(s){s=s.trim().replace(/-/g,'+').replace(/_/g,'/').replace(/\s/g,''); while(s.length%4)s+='='; var bin=atob(s); var b=new Uint8Array(bin.length); for(var i=0;i<bin.length;i++)b[i]=bin.charCodeAt(i); return new TextDecoder('utf-8').decode(b);}
 function hexdec(s){s=s.replace(/\s|0x|\\x/gi,''); if(!/^[0-9a-f]+$/i.test(s)||s.length%2) throw 0; var b=new Uint8Array(s.length/2); for(var i=0;i<b.length;i++)b[i]=parseInt(s.substr(i*2,2),16); return new TextDecoder('utf-8').decode(b);}
 function rot13(s){return s.replace(/[a-z]/gi,function(c){var o=c<='Z'?65:97; return String.fromCharCode((c.charCodeAt(0)-o+13)%26+o);});}
 function printable(t){if(!t)return false; var ok=0; for(var i=0;i<t.length;i++){var c=t.charCodeAt(i); if(c>=32||c===9||c===10||c===13)ok++;} return ok/t.length>0.92 && t.indexOf('\ufffd')<0;}
 function tryDec(m,s){try{ if(m==='b64')return b64dec(s); if(m==='hex')return hexdec(s); if(m==='url')return decodeURIComponent(s); if(m==='rot13')return rot13(s);}catch(e){} return null;}
 $('dec-go').addEventListener('click',function(){
  var s=$('dec-in').value, m=$('dec-mode').value, out=[];
  (m==='auto'?['b64','hex','url']:[m]).forEach(function(k){var r=tryDec(k,s); if(r!==null&&(m!=='auto'||(printable(r)&&r!==s))) out.push('['+k.toUpperCase()+']\n'+r);});
  $('dec-out').value=out.length?out.join('\n\n'):'No se pudo decodificar (¿formato distinto o texto no legible?).';
 });
 $('enc-go').addEventListener('click',function(){
  var s=$('dec-in').value, m=$('enc-mode').value, b=new TextEncoder().encode(s), r='';
  if(m==='b64'){var bin=''; for(var i=0;i<b.length;i++)bin+=String.fromCharCode(b[i]); r=btoa(bin);} else if(m==='hex'){r=Array.prototype.map.call(b,function(x){return ('0'+x.toString(16)).slice(-2);}).join('');} else r=encodeURIComponent(s);
  $('dec-out').value=r;
 });
 /* ---- fechas ---- */
 function showTime(d){ if(isNaN(d)){$('time-out').textContent='Formato no reconocido.'; return;} var s=Math.floor(d.getTime()/1000), diff=Math.round((Date.now()-d.getTime())/1000), a=Math.abs(diff);
  var rel=a<90?a+' s':a<5400?Math.round(a/60)+' min':a<172800?Math.round(a/3600)+' h':Math.round(a/86400)+' días';
  $('time-out').textContent='UTC     '+d.toISOString()+'\nLocal   '+d.toString()+'\nEpoch s '+s+'\nEpoch ms '+d.getTime()+'\n'+(diff>=0?'hace ':'dentro de ')+rel;}
 $('time-go').addEventListener('click',function(){var v=$('time-in').value.trim(); if(/^\d+$/.test(v)){var n=Number(v); showTime(new Date(v.length>=12?n:n*1000));} else showTime(new Date(v));});
 $('time-now').addEventListener('click',function(){$('time-in').value=new Date().toISOString(); showTime(new Date());});
 /* ---- hash ---- */
 $('hash-in').addEventListener('input',function(){
  var v=this.value.trim(), r=[]; if(!v){$('hash-out').textContent=''; return;}
  if(/^\$2[aby]\$/.test(v))r.push('bcrypt'); else if(/^\$6\$/.test(v))r.push('SHA-512 crypt'); else if(/^\$5\$/.test(v))r.push('SHA-256 crypt'); else if(/^\$1\$/.test(v))r.push('MD5 crypt'); else if(/^\$argon2/.test(v))r.push('Argon2');
  else if(/^[a-f0-9]+$/i.test(v)){var L={32:'MD5 · NTLM · MD4',40:'SHA-1',56:'SHA-224',64:'SHA-256 · SHA3-256 · BLAKE2s',96:'SHA-384',128:'SHA-512 · SHA3-512 · BLAKE2b'}; if(L[v.length])r.push(L[v.length]+' ('+v.length+' hex)'); else r.push('Longitud '+v.length+': no coincide con un hash habitual');}
  else r.push('No parece un hash hexadecimal');
  $('hash-out').textContent=r.join('\n');
 });
 /* ---- IP / CIDR ---- */
 function ip2n(ip){var p=ip.split('.').map(Number); return ((p[0]*256+p[1])*256+p[2])*256+p[3];}
 function n2ip(n){return [Math.floor(n/16777216)%256,Math.floor(n/65536)%256,Math.floor(n/256)%256,n%256].join('.');}
 function in4(ip,base,bits){var s=Math.pow(2,32-bits); return ip2n(ip)>=ip2n(base)&&ip2n(ip)<ip2n(base)+s;}
 function cls4(ip){ var T=[['10.0.0.0',8,'privada (RFC 1918)'],['172.16.0.0',12,'privada (RFC 1918)'],['192.168.0.0',16,'privada (RFC 1918)'],['127.0.0.0',8,'loopback'],['169.254.0.0',16,'link-local'],['100.64.0.0',10,'CGNAT (RFC 6598)'],['192.0.2.0',24,'documentación (TEST-NET-1)'],['198.51.100.0',24,'documentación (TEST-NET-2)'],['203.0.113.0',24,'documentación (TEST-NET-3)'],['224.0.0.0',4,'multicast'],['240.0.0.0',4,'reservada'],['0.0.0.0',8,'«esta red»']]; for(var i=0;i<T.length;i++) if(in4(ip,T[i][0],T[i][1])) return T[i][2]; return 'pública'; }
 $('ip-in').addEventListener('input',function(){
  var v=this.value.trim(), o=$('ip-out'); if(!v){o.textContent=''; return;}
  var m=v.match(/^((?:\d{1,3}\.){3}\d{1,3})(?:\/(\d{1,2}))?$/);
  if(m&&m[1].split('.').every(function(x){return +x<=255;})){
   var lines=['IPv4  '+m[1],'Tipo  '+cls4(m[1])];
   if(m[2]!==undefined&&+m[2]<=32){var b=+m[2], size=Math.pow(2,32-b), net=Math.floor(ip2n(m[1])/size)*size;
    lines.push('Red   '+n2ip(net)+'/'+b,'Máscara '+n2ip(4294967296-size),'Primera '+n2ip(b>=31?net:net+1),'Última  '+n2ip(b>=31?net+size-1:net+size-2),'Difusión '+n2ip(net+size-1),'Direcciones '+size+(b<31?'  ·  hosts '+(size-2):''));}
   o.textContent=lines.join('\n'); return; }
  if(v.indexOf(':')>=0&&/^[0-9a-f:.\/]+$/i.test(v)){ var l=v.toLowerCase(), t='global unicast';
   if(l==='::1')t='loopback'; else if(l==='::')t='no especificada'; else if(/^fe[89ab]/.test(l))t='link-local'; else if(/^f[cd]/.test(l))t='ULA (privada)'; else if(/^ff/.test(l))t='multicast'; else if(/^2001:0?db8/.test(l))t='documentación';
   o.textContent='IPv6  '+v+'\nTipo  '+t; return; }
  o.textContent='Formato no reconocido.';
 });
})();
</script>"""

def web_tools(mode=MODE_CRIME):
    return web_page("Herramientas", _TOOLS_HTML, extra_tail=_TOOLS_JS, mode=mode)

_BROWSER_JS = r"""<script>
(function(){
 function $(s,r){return (r||document).querySelector(s);} function $$(s,r){return [].slice.call((r||document).querySelectorAll(s));}
 var MODE=$('.mode-switch .active-cyber')?'cyber':'crime';
 function typing(t){var n=(t.tagName||'').toLowerCase(); return n==='input'||n==='textarea'||n==='select'||t.isContentEditable;}
 /* ---- autocompletado del buscador ---- */
 $$('.searchbar input[name=q]').forEach(function(inp){
  var box=document.createElement('ul'); box.className='sugg'; box.hidden=true; inp.parentNode.appendChild(box);
  var items=[], sel=-1, tmr=null, last='';
  function hide(){box.hidden=true; sel=-1; last='';}
  function render(){box.innerHTML=''; items.forEach(function(it,i){var li=document.createElement('li'); if(i===sel)li.className='on';
   var a=document.createElement('span'); a.textContent=it.t; var k=document.createElement('em'); k.textContent=it.k; li.appendChild(a); li.appendChild(k);
   li.addEventListener('mousedown',function(e){e.preventDefault(); pick(i);}); box.appendChild(li);}); box.hidden=!items.length;}
  function pick(i){inp.value=items[i].t; hide(); inp.form.submit();}
  inp.addEventListener('input',function(){clearTimeout(tmr); var v=inp.value.trim(); if(v.length<2){hide(); return;}
   tmr=setTimeout(function(){ if(v===last)return; last=v;
    fetch('/api/sugerir?q='+encodeURIComponent(v)+'&mode='+MODE).then(function(r){return r.json();}).then(function(d){ if(inp.value.trim()!==v)return; items=d; sel=-1; render(); }).catch(function(){}); },150);});
  inp.addEventListener('keydown',function(e){ if(box.hidden||!items.length)return;
   if(e.key==='ArrowDown'){e.preventDefault(); sel=(sel+1)%items.length; render();}
   else if(e.key==='ArrowUp'){e.preventDefault(); sel=(sel-1+items.length)%items.length; render();}
   else if(e.key==='Enter'&&sel>=0){e.preventDefault(); pick(sel);}
   else if(e.key==='Escape'){hide();}});
  inp.addEventListener('blur',function(){setTimeout(hide,150);});
 });
 /* ---- filtros, orden y exportación de resultados ---- */
 var rl=$('#rlist');
 if(rl){
  var cards=$$('.card',rl);
  function dl(name,mime,text){var a=document.createElement('a'); a.href=URL.createObjectURL(new Blob([text],{type:mime})); a.download=name; document.body.appendChild(a); a.click(); a.remove();}
  function visible(){return cards.filter(function(c){return !c.hidden;});}
  function apply(){
   var q=$('#rf-q').value.toLowerCase().trim(), t=$('#rf-type').value, c=$('#rf-country').value, sa=$('#rf-sanc').checked, so=$('#rf-sort').value;
   var thr=+$('#rf-rel').value, low=0;
   var vis=cards.filter(function(el){var d=el.dataset; var ok=(!q||d.name.indexOf(q)>=0||el.textContent.toLowerCase().indexOf(q)>=0)&&(!t||d.type===t)&&(!c||d.country.toLowerCase()===c.toLowerCase())&&(!sa||+d.sanc>0); if(ok&&+d.score<thr){low++; ok=false;} el.hidden=!ok; return ok;});
   var s=vis.slice();
   if(so==='src')s.sort(function(a,b){return b.dataset.src-a.dataset.src||a.dataset.i-b.dataset.i;});
   else if(so==='ev')s.sort(function(a,b){return b.dataset.ev-a.dataset.ev||a.dataset.i-b.dataset.i;});
   else if(so==='name')s.sort(function(a,b){return a.dataset.name.localeCompare(b.dataset.name);});
   else s.sort(function(a,b){return a.dataset.i-b.dataset.i;});
   s.forEach(function(el){rl.appendChild(el);});
   $('#rf-count').textContent='Mostrando '+vis.length+' de '+cards.length;
   $('#rf-low').innerHTML=low?(' · '+low+' ocultos por relevancia · <a href="#" id="rf-all">mostrar todo</a>'):'';
   $('#rx-stix').href='/exportar/stix?ids='+vis.slice(0,300).map(function(el){return el.dataset.id;}).join(',');
   var md=$('#rx-md'); if(md)md.href=md.dataset.base+vis.slice(0,50).map(function(el){return el.dataset.id;}).join(',');
  }
  ['rf-q','rf-type','rf-country','rf-sanc','rf-sort','rf-rel'].forEach(function(id){var el=document.getElementById(id); el.addEventListener(id==='rf-q'?'input':'change',apply);});
  function rows(){return visible().map(function(el){var d=el.dataset; return {id:+d.id,nombre:d.nm,tipo:d.type,pais:d.country,fuentes:+d.src,evidencias:+d.ev,senalamientos:+d.sanc,url:location.origin+'/e/'+d.id};});}
  $('#rx-json').addEventListener('click',function(e){e.preventDefault(); dl('resultados.json','application/json',JSON.stringify(rows(),null,1));});
  $('#rx-csv').addEventListener('click',function(e){e.preventDefault(); var r=rows(), k=['id','nombre','tipo','pais','fuentes','evidencias','senalamientos','url'];
   dl('resultados.csv','text/csv',[k.join(',')].concat(r.map(function(o){return k.map(function(x){return '"'+String(o[x]).replace(/"/g,'""')+'"';}).join(',');})).join('\n'));});
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('#rf-all'); if(a){e.preventDefault(); $('#rf-rel').value='0'; apply();}});
  var pr={}; try{pr=JSON.parse($('#rtools').dataset.preset||'{}');}catch(e){}
  function setSel(id,val){ if(!val)return; var sl=document.getElementById(id), lv=String(val).toLowerCase(), f=null;
   [].forEach.call(sl.options,function(o){if(o.value.toLowerCase()===lv||o.text.toLowerCase()===lv)f=o;});
   if(!f){f=document.createElement('option'); f.textContent=val; sl.appendChild(f);} sl.value=f.value||f.text; }
  setSel('rf-type',pr.type); setSel('rf-country',pr.country); if(pr.sanc)$('#rf-sanc').checked=true;
  apply();
 }
 /* ---- paleta de comandos (Ctrl+K) y atajo / ---- */
 var CMDS=[['🏠 Inicio · Crimen','/?mode=crime'],['🏠 Inicio · Cyber','/?mode=cyber'],['📡 Telegram · panel','/telegram'],['🛰️ Telegram · Escáner','/telegram#escaner'],
  ['💬 Telegram · Mensajes','/telegram#mensajes'],['🧬 Telegram · IOCs y C2','/telegram#iocs'],['👥 Telegram · Grupos','/telegram#grupos'],['🕘 Historial','/historial'],['📚 Fuentes','/fuentes'],['🧰 Herramientas','/herramientas'],['🗂️ Búsqueda por lotes','/lote'],['⭐ Seguimiento','/seguimiento']];
 var pal=null, pin=null, pul=null, pitems=[], psel=0, ptmr=null;
 function build(){
  pal=document.createElement('div'); pal.id='pal'; pal.hidden=true;
  pal.innerHTML='<div class="pal-box"><input placeholder="Escribe un comando o una búsqueda…  (Esc para cerrar)" autocomplete="off" spellcheck="false"><ul></ul></div>';
  document.body.appendChild(pal); pin=$('input',pal); pul=$('ul',pal);
  pal.addEventListener('mousedown',function(e){if(e.target===pal)closePal();});
  pin.addEventListener('input',refresh);
  pin.addEventListener('keydown',function(e){
   if(e.key==='ArrowDown'){e.preventDefault(); psel=Math.min(psel+1,pitems.length-1); draw();}
   else if(e.key==='ArrowUp'){e.preventDefault(); psel=Math.max(psel-1,0); draw();}
   else if(e.key==='Enter'){e.preventDefault(); if(pitems[psel])run(pitems[psel]);}
   else if(e.key==='Escape'){closePal();}});
 }
 function run(it){closePal(); if(it.fn)it.fn(); else location.href=it.href;}
 function draw(){pul.innerHTML=''; pitems.forEach(function(it,i){var li=document.createElement('li'); if(i===psel)li.className='on'; li.textContent=it.t; li.addEventListener('mousedown',function(e){e.preventDefault(); run(it);}); pul.appendChild(li);});}
 function refresh(){
  var v=pin.value.trim(), lv=v.toLowerCase(), base=[];
  CMDS.forEach(function(c){if(!lv||c[0].toLowerCase().indexOf(lv)>=0)base.push({t:c[0],href:c[1]});});
  if(typeof toggleEasy==='function'&&(!lv||'lectura fácil accesibilidad'.indexOf(lv)>=0))base.push({t:'Aa Activar / desactivar lectura fácil',fn:toggleEasy});
  if(typeof toggleEco==='function'&&(!lv||'ahorro rendimiento'.indexOf(lv)>=0))base.push({t:'⚡ Activar / desactivar modo ahorro',fn:toggleEco});
  pitems=base; psel=0;
  if(v.length>=2){
   var srch=[{t:'🔎 Buscar «'+v+'» · Crimen',href:'/buscar?q='+encodeURIComponent(v)+'&mode=crime'},{t:'🔎 Buscar «'+v+'» · Cyber',href:'/buscar?q='+encodeURIComponent(v)+'&mode=cyber'},
    {t:'💬 Mensajes de Telegram con «'+v+'»',href:'/telegram?q='+encodeURIComponent(v)+'#mensajes'}];
   var fixed=base.length?base.concat(srch):srch; pitems=fixed;      /* si coincide un comando, va primero */
   clearTimeout(ptmr); ptmr=setTimeout(function(){fetch('/api/sugerir?q='+encodeURIComponent(v)+'&mode='+MODE).then(function(r){return r.json();}).then(function(d){
    if(pin.value.trim()!==v)return; var extra=d.slice(0,5).map(function(x){return {t:'↳ '+x.t+'  ('+x.k+')',href:'/buscar?q='+encodeURIComponent(x.t)+'&mode='+MODE};}); pitems=fixed.concat(extra); draw();}).catch(function(){});},150);
  }
  draw();
 }
 function openPal(){if(!pal)build(); pal.hidden=false; pin.value=''; refresh(); setTimeout(function(){pin.focus();},0);}
 function closePal(){if(pal)pal.hidden=true;}
 document.addEventListener('keydown',function(e){
  if((e.ctrlKey||e.metaKey)&&(e.key==='k'||e.key==='K')){e.preventDefault(); if(pal&&!pal.hidden)closePal(); else openPal(); return;}
  if(e.key==='/'&&!e.ctrlKey&&!e.metaKey&&!e.altKey&&!typing(e.target)){var s=$('.searchbar input[name=q]'); if(s){e.preventDefault(); s.focus(); s.select();}}
 });
 /* ---- seguimiento ⭐ y botones de copiar ---- */
 function setStar(b,on){b.classList.toggle('on',on); b.textContent=on?'★':'☆'; b.title=on?'Quitar de seguimiento':'Añadir a seguimiento';}
 function wsync(){
  $$('.card[data-id]').forEach(function(card){ if(!card.querySelector('.wstar')){var b=document.createElement('button'); b.type='button'; b.className='wstar'; b.dataset.id=card.dataset.id; b.textContent='☆'; card.appendChild(b);} });
  if(!$('.wstar'))return;
  fetch('/api/seguidos').then(function(r){return r.json();}).then(function(ids){var m={}; ids.forEach(function(i){m[String(i)]=1;}); $$('.wstar').forEach(function(b){setStar(b,!!m[b.dataset.id]);});}).catch(function(){});
 }
 document.addEventListener('click',function(e){
  var b=e.target.closest&&e.target.closest('.wstar');
  if(b){ e.preventDefault(); var p=new URLSearchParams(); p.set('eid',b.dataset.id); p.set('tok',(typeof _TOK!=='undefined'?_TOK:''));
   fetch('/seguir',{method:'POST',body:p}).then(function(r){return r.json();}).then(function(d){ if(d.error)return; setStar(b,d.on); var tr=b.closest('#wtable tr'); if(tr&&!d.on)tr.remove(); }).catch(function(){}); return; }
  var c=e.target.closest&&e.target.closest('[data-cp]');
  if(c){ var t=c.dataset.cp; if(navigator.clipboard)navigator.clipboard.writeText(t).catch(function(){}); var o=c.textContent; c.textContent='✓ Copiado'; setTimeout(function(){c.textContent=o;},1200); }
 });
 wsync();
 /* ---- traducción de la interfaz (español original → EN / PT) ---- */
 var UISKIP='script,style,code,pre,textarea,svg,canvas,noscript,kbd,.msg-card,.gitems,tbody,.examples-group .pill,.chips .pill,.sugg,#pal,.notr,.tool-pre,.ioc-group pre,.repo-name,.repo-topics,.repo-meta,.repo-vis,.scan-live-list,.card,#rf-country,#rf-type,.kpi b,.fstat h2,.localbox,#i18n-toast';
 var UINODES=[], UIATTR=[], UIMAP={}, uiLang='es', uiBusy=false, uiPend=false, uiTmr=null;
 function okText(s){return /[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]{3}/.test(s)&&!/^[\w.+-]+@[\w.-]+$/.test(s)&&!/^(https?:|www\.)/i.test(s)&&!/[{}]|=>|<\/?[a-z]/i.test(s);}
 function norm(s){return s.replace(/\s+/g,' ').trim();}
 function skipEl(el){return !el||!el.closest||!!el.closest(UISKIP);}
 function collect(root){
  var nodes=[], attrs=[], w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,null,false), n;
  while((n=w.nextNode())){ if(n.__t)continue; var v=n.nodeValue; if(!v||!v.trim())continue; var c=norm(v); if(c.length<3||!okText(c))continue; if(skipEl(n.parentNode))continue; nodes.push({n:n,c:c}); }
  [].forEach.call(root.querySelectorAll('[placeholder],[title]'),function(el){ if(skipEl(el))return;
   ['placeholder','title'].forEach(function(a){var v=el.getAttribute(a); if(v&&el['__a_'+a]===undefined){var c=norm(v); if(c.length>=3&&okText(c))attrs.push({el:el,a:a,c:c});}});});
  return {nodes:nodes,attrs:attrs};
 }
 function postTr(items,lang){var b=new URLSearchParams(); b.set('lang',lang); b.set('items',JSON.stringify(items)); b.set('tok',(typeof _TOK!=='undefined'?_TOK:'')); return fetch('/api/tr',{method:'POST',body:b}).then(function(r){return r.json();});}
 function toast(t){var e=document.getElementById('i18n-toast'); if(!e){e=document.createElement('div'); e.id='i18n-toast'; e.hidden=true; document.body.appendChild(e);} if(!t){e.hidden=true; return;} e.hidden=false; e.textContent=t;}
 async function uiApply(lang){
  if(uiBusy){uiPend=true; return;} uiBusy=true;
  try{
   var c=collect(document.body), need=[], seen={};
   c.nodes.concat(c.attrs).forEach(function(x){ if(!UIMAP[lang+'|'+x.c]&&!seen[x.c]){seen[x.c]=1; need.push(x.c);} });
   for(var i=0;i<need.length;i+=40){
    var part=need.slice(i,i+40); if(need.length>40)toast('🌐 Traduciendo la interfaz… '+i+'/'+need.length);
    var d=await postTr(part,lang);
    if(d.error){toast('⚠ '+d.error); setTimeout(function(){toast('');},5000); return;}
    part.forEach(function(k,j){ if(d.out[j])UIMAP[lang+'|'+k]=d.out[j]; });
   }
   if(uiLang!==lang)return;
   c.nodes.forEach(function(x){ var t=UIMAP[lang+'|'+x.c]; if(!t||x.n.__t)return; var m=x.n.nodeValue.match(/^(\s*)[\s\S]*?(\s*)$/);
    x.n.__o=x.n.nodeValue; x.n.nodeValue=(m?m[1]:'')+t+(m?m[2]:''); x.n.__t=lang; UINODES.push(x.n); });
   c.attrs.forEach(function(x){ var t=UIMAP[lang+'|'+x.c]; if(!t)return; x.el['__a_'+x.a]=x.el.getAttribute(x.a); x.el.setAttribute(x.a,t); UIATTR.push(x); });
   toast('');
  }catch(e){ toast('⚠ No se pudo traducir la interfaz'); setTimeout(function(){toast('');},5000); }
  finally{ uiBusy=false; if(uiPend){uiPend=false; setTimeout(function(){if(uiLang!=='es')uiApply(uiLang);},300);} }
 }
 function uiRestore(){
  UINODES.forEach(function(n){ if(n.__o!==undefined)n.nodeValue=n.__o; n.__t=null; }); UINODES=[];
  UIATTR.forEach(function(x){ var o=x.el['__a_'+x.a]; if(o!==undefined)x.el.setAttribute(x.a,o); x.el['__a_'+x.a]=undefined; }); UIATTR=[];
 }
 function uiTranslate(lang){ uiLang=lang; document.documentElement.lang=lang; uiRestore(); if(lang==='es'){toast(''); return;} uiApply(lang); }
 new MutationObserver(function(){ if(uiLang==='es')return; clearTimeout(uiTmr); uiTmr=setTimeout(function(){uiApply(uiLang);},500); }).observe(document.body,{childList:true,subtree:true});
 function curLang(){return (typeof _TradLangs!=='undefined'&&_TradLangs.target)||'es';}
 function updTrexp(){ var t=curLang(); $$('a.trexp').forEach(function(a){var b=a.dataset.base; a.href=b+(b.slice(-1)==='?'?'':'&')+'lang='+t+'&traducir=1';}); }
 var _sl=window.setLang;
 if(typeof _sl==='function'){ window.setLang=function(l){ _sl(l); uiTranslate(l); updTrexp(); document.dispatchEvent(new CustomEvent('osint-lang',{detail:l})); }; }
 updTrexp();
 if(curLang()!=='es')uiTranslate(curLang());
})();
</script>"""

def web_home(mode=MODE_CRIME):
    stats = web_stats_data(mode)
    n_src = sum(1 for s in SOURCES.values() if s.enabled and s.applies(mode))
    is_cyber = mode == MODE_CYBER
    examples_html = ""
    for cat, items in EXAMPLES.get(mode, {}).items():
        pills = "".join(
            f'<a class="pill {"cyber" if is_cyber else ""}{kind_css(classify_cyber(it)) if is_cyber else ""}" '
            f'href="/buscar?q={urllib.parse.quote(it)}&mode={mode}">'
            f'{html.escape(it)}</a>' for it in items)
        examples_html += (f'<div class="examples-group">'
            f'<span class="examples-cat {"cyber" if is_cyber else ""}">{html.escape(cat)}</span>'
            f'{pills}</div>')
    recent_html = ""
    if stats["recent_searches"]:
        recent_html = f'<h3 class="{"cyber" if is_cyber else ""}" style="margin-top:1rem">Últimas búsquedas</h3>'
        for r in stats["recent_searches"]:
            q_enc = urllib.parse.quote(r["query"])
            recent_html += (f'<a class="recent-item" href="/historial/{r["id"]}">'
                f'<span class="rq">{html.escape(r["query"])}</span>'
                f'<span class="rm">#{r["id"]} · {r["n_results"]} · {html.escape(relative_time(r["ran_at"]))}</span></a>')
    st = db_stats(mode)
    stat_cls = "stat cyber" if is_cyber else "stat"
    stats_html = "".join(f'<div class="{stat_cls}"><b>{v:,}</b>{k}</div>' for k, v in st.items())
    stats_json = _json_for_script(stats)
    try:
        dstats = cracker_dict_stats()
        dict_html = (f'<div class="notice dict">🧠 Diccionario crackers: '
                     f'<b>{dstats["names"]}</b> nombres · cargado desde '
                     f'<b>{dstats["loaded_from"]}</b> ({html.escape(dstats["path"])})</div>')
    except Exception:
        dict_html = ""
    h3c = "cyber" if is_cyber else ""
    legend_html = cyber_legend_html(stats.get("kinds")) if is_cyber else ""
    clear_html = _clear_form("base_modo", "🗑 Limpiar base " + mode, "¿Borrar TODA la base del modo " + mode + "?\n\n"
                             "Se borran entidades, evidencias, señalamientos, alias y su historial de búsquedas.\n"
                             "NO se toca Telegram ni el otro modo.", back="/?mode=" + mode, mode=mode)
    repos_html = _repos_html()
    services_html = f"""
    <section class="services-section" id="servicios">
      <h3 class="{h3c}">💼 Threat Intelligence as a Service</h3>
      <p class="services-lead">Inteligencia accionable diseñada para SOC, CTI y toma de decisiones.
        ¿Te interesa alguno de estos servicios? Escríbeme y lo hablamos.</p>
      <div class="plans-grid">
        <div class="plan-card">
          <span class="plan-icon">📊</span>
          <div class="plan-name">Basic Intelligence</div>
          <p class="plan-desc">1-2 CTI reports monthly + IOCs + executive summary.</p>
          <div class="plan-price">1.200 – 2.500 €/mo</div>
        </div>
        <div class="plan-card">
          <span class="plan-icon">🛰️</span>
          <div class="plan-name">Standard Monitoring</div>
          <p class="plan-desc">Continuous monitoring + alerts + 4 reports/mo + support.</p>
          <div class="plan-price">3.500 – 6.000 €/mo</div>
        </div>
        <div class="plan-card featured">
          <span class="plan-icon">👑</span>
          <div class="plan-name">Premium Retainer <span class="plan-tag">Top</span></div>
          <p class="plan-desc">Prioritized monitoring + on-demand briefings + custom correlation.</p>
          <div class="plan-price">7.000 – 15.000 €/mo</div>
        </div>
        <div class="plan-card">
          <span class="plan-icon">🔍</span>
          <div class="plan-name">Custom Dossier</div>
          <p class="plan-desc">Deep-dive report (KillNet / NoName style analysis) + MITRE ATT&amp;CK.</p>
          <div class="plan-price">2.500 – 8.000 €</div>
        </div>
        <div class="plan-card">
          <span class="plan-icon">⚙️</span>
          <div class="plan-name">Custom Tooling</div>
          <p class="plan-desc">OSINT automation &amp; tool development (Nebula/Diabolic style).</p>
          <div class="plan-price">Desde 3.000 €</div>
        </div>
      </div>

      <h3 class="{h3c}">📬 Contacto</h3>
      <div class="contact-grid">
        <div class="contact-item"><span class="icon">✉️</span>
          <a href="mailto:KiraSecurity@proton.me">KiraSecurity@proton.me</a></div>
        <div class="contact-item"><span class="icon">🐙</span>
          <a href="https://github.com/Condor2026" target="_blank" rel="noopener noreferrer nofollow">github.com/Condor2026</a></div>
        <div class="contact-item"><span class="icon">𝕏</span>
          <a href="https://x.com/PurpleCondors" target="_blank" rel="noopener noreferrer nofollow">@PurpleCondors</a></div>
        <div class="contact-item"><span class="icon">🛡️</span>
          <a href="https://virustotal.com/gui/user/KiraSecurity" target="_blank" rel="noopener noreferrer nofollow">VirusTotal</a></div>
        <div class="contact-item"><span class="icon">💼</span>
          <a href="https://freelancer.com/u/condor2026ghost" target="_blank" rel="noopener noreferrer nofollow">Freelancer</a></div>
        <div class="contact-item"><span class="icon">🛠️</span>
          <a href="https://es.fiverr.com/elcondor2026/" target="_blank" rel="noopener noreferrer nofollow">Fiverr</a></div>
      </div>

      <h3 class="{h3c}">📂 Proyectos públicos · @Condor2026</h3>
      <div class="repo-grid">{repos_html}</div>
      <p class="muted" style="margin-top:.8rem"><a href="https://github.com/Condor2026?tab=repositories" target="_blank" rel="noopener noreferrer nofollow">Ver todos los repositorios en GitHub →</a></p>

      <div class="opsec-box">
        <p>🔒 <strong>NDA available on request.</strong><br>
          All communications encrypted and secure.</p>
      </div>
    </section>
    """
    body = f"""
    <div class="grid">
      <div>
        <p class="muted">Modo <b>{mode.upper()}</b> · buscador sobre <b>{n_src}</b> fuentes públicas.</p>
        <form class="searchbar" method="get" action="/buscar">
          <input type="hidden" name="mode" value="{mode}">
          <input name="q" placeholder="{'LockBit, Lazarus Group, DarkStorm Team…' if is_cyber else 'Cartel de Sinaloa, MS-13, Al Qaeda…'}" autofocus autocomplete="off">
          <button>Buscar</button>
        </form>
        {dict_html}
        <p class="muted kbd-hint">⌨️ <kbd>/</kbd> enfoca el buscador · <kbd>Ctrl</kbd>+<kbd>K</kbd> paleta de comandos · <a href="/herramientas">🧰 Herramientas</a> · <a href="/lote">🗂️ Lote</a> · <a href="/seguimiento">⭐ Seguimiento</a></p>
        {legend_html}
        <h3 class="{h3c}">Ejemplos</h3>
        {examples_html}
      </div>
      <div>
        <h3 class="{h3c}">Estadísticas [{mode}]</h3>
        {stats_html}
        {clear_html}
        {recent_html}
      </div>
    </div>
    <h3 class="{h3c}" style="margin-top:2.4rem">🌍 Mapa mundial · modo {mode}</h3>
    <div class="map-container" id="worldmap">
      <div class="map-toolbar">
        <button id="map-zoom-in" title="Acercar">＋</button>
        <button id="map-zoom-out" title="Alejar">−</button>
        <button id="map-reset" title="Reset">⟲</button>
        <div class="sep"></div>
        <button id="map-filter" title="Solo con datos">Filtrar</button>
        <button id="map-mode" title="Claro/oscuro">◐</button>
        <div class="sep"></div>
        <button id="map-export" title="SVG">SVG</button>
      </div>
      <div class="map-empty">Cargando mapa…</div>
    </div>
    <div class="map-legend" id="map-legend"></div>
    <h3 class="{h3c}" style="margin-top:2.4rem">Panel de datos · {mode}</h3>
    <div class="charts-grid {"cyber" if is_cyber else ""}">
      <div class="chart"><h5>Top entidades por evidencias</h5><canvas id="chart-top"></canvas></div>
      <div class="chart"><h5>{"Distribución por tipo (cyber)" if is_cyber else "Distribución por tipo"}</h5><canvas id="chart-type"></canvas></div>
      <div class="chart"><h5>Búsquedas · 14 días</h5><canvas id="chart-search"></canvas></div>
      <div class="chart"><h5>Evidencias por fuente</h5><canvas id="chart-sources"></canvas></div>
    </div>
    {services_html}
    """
    extra_tail = f"<script>window.OSINT_STATS = {stats_json};</script>"
    return web_page("Cyber" if is_cyber else "Crime", body, extra_tail=extra_tail, mode=mode)

def web_sources_page():
    rows = []
    for slug, s in SOURCES.items():
        badge = '<span class="tag src">ON</span>' if s.enabled else '<span class="tag">off</span>'
        cat_cls = "cyber" if s.category == MODE_CYBER else "crime"
        kind = "evidencia" if s.evidence_only else "entidades"
        scan = " · volcado/feed completo" if s.full_scan else ""
        archived_badge = ""
        archived_note = ""
        if getattr(s, "archived", False):
            note = getattr(s, "archive_note", "") or "Fuente archivada"
            archived_badge = (f' <span class="tag archived" title="{html.escape(note, quote=True)}">'
                              f'ARCHIVADO</span>')
            archived_note = (f'<div class="notice archived">📦 {html.escape(note)}</div>')
        rows.append(f'<div class="card"><span class="tag {cat_cls}">{s.category}</span> {badge}'
            f'{archived_badge} '
            f'<b>{html.escape(s.name)}</b>'
            f'<div class="muted">{html.escape(s.description)}</div>'
            f'{archived_note}'
            f'<div class="muted" style="margin-top:.35rem">slug: <code style="color:#a5f3fc">{html.escape(slug)}</code>'
            f' · aporta {kind}{scan}</div></div>')
    return web_page("Fuentes", "<h2>Fuentes integradas</h2>" + "".join(rows))

# ------------------------------------------------------------------------------
# PANEL WEB — HISTORIAL (v1.10.0)
# ------------------------------------------------------------------------------

def web_history_page(query=None, mode=None, page=1, per_page=50):
    total = history_count(query=query, mode=mode)
    pages = max(1, (total + per_page - 1) // per_page)
    page = max(1, min(page, pages))
    rows = history_list(query=query, mode=mode, limit=per_page, offset=(page - 1) * per_page)
    # Filtros
    q_val = html.escape(query or "", quote=True)
    opts = [("", "Todos"), (MODE_CRIME, "Crime"), (MODE_CYBER, "Cyber")]
    sel_html = "".join(
        f'<option value="{v}"{" selected" if (mode or "") == v else ""}>{lbl}</option>'
        for v, lbl in opts)
    form = (f'<form class="hist-filters" method="get" action="/historial">'
            f'<input name="q" value="{q_val}" placeholder="Buscar en historial (substring)…" autocomplete="off">'
            f'<select name="mode">{sel_html}</select>'
            f'<button>Filtrar</button></form>')
    # Cabecera
    head = ('<div class="hist-head">'
            '<div>ID</div><div>Modo</div><div>Consulta</div>'
            '<div style="text-align:right">Fecha</div>'
            '<div style="text-align:right">Acciones</div></div>')
    if not rows:
        body = (f'<h2>🧠 Historial / memoria</h2>'
                f'<p class="muted">{total} búsquedas registradas.</p>'
                f'{form}'
                f'<div class="notice">Sin búsquedas que coincidan con el filtro.</div>')
        return web_page("Historial", body)
    items = []
    for r in rows:
        cat_cls = "cyber" if r["category"] == MODE_CYBER else "crime"
        q_enc = urllib.parse.quote(r["query"])
        q_esc = html.escape(r["query"])
        date_short = r["ran_at"][:16].replace("T", " ")
        items.append(
            f'<div class="hist-row">'
            f'<div class="hid">#{r["id"]}</div>'
            f'<div class="hcat {cat_cls}">{html.escape(r["category"].upper())}</div>'
            f'<div class="hq"><a href="/historial/{r["id"]}">{q_esc}</a></div>'
            f'<div class="hn">{html.escape(date_short)}</div>'
            f'<div class="ha">'
            f'<a href="/historial/{r["id"]}">Ver</a>'
            f'<a class="live" href="/buscar?q={q_enc}&mode={r["category"]}">En vivo</a>' +
            _clear_form("historial_item", "🗑", "¿Borrar esta búsqueda del historial?", back="/historial", mini=True, id=r["id"]) +
            '</div></div>')
    # Paginación
    pag = ['<div class="pagination">']
    if page > 1:
        pag.append(f'<a href="/historial?q={urllib.parse.quote(query or "")}&mode={mode or ""}&page={page-1}">« Ant</a>')
    span = 2
    for p in range(max(1, page - span), min(pages, page + span) + 1):
        if p == page:
            pag.append(f'<span class="cur">{p}</span>')
        else:
            pag.append(f'<a href="/historial?q={urllib.parse.quote(query or "")}&mode={mode or ""}&page={p}">{p}</a>')
    if page < pages:
        pag.append(f'<a href="/historial?q={urllib.parse.quote(query or "")}&mode={mode or ""}&page={page+1}">Sig »</a>')
    pag.append('</div>')
    body = (f'<h2>🧠 Historial / memoria de búsquedas</h2>'
            f'<p class="muted">{total} búsquedas · página {page} de {pages}. '
            f'Las búsquedas guardan un snapshot de las entidades devueltas: '
            f'ábrelas sin volver a consultar las fuentes.</p>'
            f'{form}' +
            _clear_form("historial_modo", "🗑 Limpiar historial crime", "¿Borrar TODO el historial de búsquedas del modo crime?\n(Entidades y evidencias se conservan.)",
                        back="/historial", mode="crime") +
            _clear_form("historial_modo", "🗑 Limpiar historial cyber", "¿Borrar TODO el historial de búsquedas del modo cyber?\n(Entidades y evidencias se conservan.)",
                        back="/historial", mode="cyber") +
            f'{head}{"".join(items)}{"".join(pag)}')
    return web_page("Historial", body)

def web_history_detail(search_id):
    h = history_get(search_id)
    if not h:
        return web_page("Historial · no encontrada",
                        f'<p class="muted">Búsqueda #{search_id} no encontrada.</p>')
    s = h["search"]; hits = h["hits"]
    cat_cls = "cyber" if s["category"] == MODE_CYBER else "crime"
    q_enc = urllib.parse.quote(s["query"])
    # Cabecera con acciones
    head = (f'<h2><span class="tag memory">🧠 MEMORIA</span> '
            f'<span class="tag {cat_cls}">{html.escape(s["category"])}</span> '
            f'#{s["id"]} · {html.escape(s["query"])}</h2>'
            f'<p class="muted">Ejecutada {html.escape(s["ran_at"][:19])} '
            f'({html.escape(relative_time(s["ran_at"]))}) · '
            f'{s["n_results"]} entidades · snapshot con {len(hits)} hits.</p>'
            f'<div class="notice memory">📦 Estás viendo una búsqueda guardada. '
            f'Los datos vienen del snapshot en la base de datos, no de las fuentes en vivo. '
            f'<a href="/buscar?q={q_enc}&mode={s["category"]}">'
            f'🔄 Reabrir en vivo (vuelve a consultar)</a>.</div>')
    if not hits:
        body = head + ('<div class="notice">Esta búsqueda no tiene snapshot '
                       '(fue anterior a v1.10.0). Ábrela en vivo para regenerarla.</div>')
        return web_page(f"Historial #{s['id']}", body)
    # Tarjetas de hits
    annotate_cyber_kinds([h_["entity"] for h_ in hits])
    cards = []
    for h_ in hits:
        e = h_["entity"]
        tipo_cls = "person" if (e.get("type") == "person") else ("org" if e.get("type") == "org" else "")
        snap_flag = ('' if h_.get("current") else
                     ' <span class="tag snapshot">snapshot</span>')
        cards.append(
            f'<div class="card memory{kind_css(e.get("kind"))}">'
            f'<a href="/e/{e["id"]}"><b>{html.escape(e.get("name") or "?")}</b></a> '
            f'{kind_tag_html(e.get("kind"))}'
            f'<span class="tag {tipo_cls}">{html.escape(e.get("type") or "unknown")}</span> '
            f'<span class="tag src">{h_.get("n_sources",0)} fuentes</span> '
            f'<span class="tag">{h_.get("n_evidence",0)} evidencias</span>'
            f'{snap_flag}'
            f'<div class="muted" style="margin-top:.4rem">'
            f'{html.escape(truncate(e.get("description") or "", 240))}</div>'
            f'</div>')
    body = head + "".join(cards)
    return web_page(f"Historial #{s['id']}", body)

# ------------------------------------------------------------------------------
# PANEL WEB — GRUPOS / HISTORIA (v1.11.0)
# ------------------------------------------------------------------------------

def _svg_months(monthly, color="#22d3ee", unit="mes"):
    if not monthly: return ""
    data = monthly[-36:]
    mx = max(n for _, n in data) or 1
    W, H, pad = 720, 110, 18
    bw = (W - 2 * pad) / len(data)
    bars = []
    for i, (m, n) in enumerate(data):
        h = max(2, (H - 36) * n / mx)
        x = pad + i * bw
        bars.append(f'<rect x="{x:.1f}" y="{H - 18 - h:.1f}" width="{max(1.5, bw - 2):.1f}" height="{h:.1f}" '
                    f'rx="2" fill="{color}" opacity="0.85"><title>{html.escape(str(m))}: {n}</title></rect>')
    lab = (f'<text x="{pad}" y="{H - 4}" fill="#7d8fa8" font-size="10">{html.escape(str(data[0][0]))}</text>'
           f'<text x="{W - pad}" y="{H - 4}" fill="#7d8fa8" font-size="10" text-anchor="end">{html.escape(str(data[-1][0]))}</text>'
           f'<text x="{pad}" y="10" fill="#7d8fa8" font-size="10">máx {mx}/{unit}</text>')
    return (f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" xmlns="http://www.w3.org/2000/svg">'
            f'{"".join(bars)}{lab}</svg>')

def _svg_hbars(items, width=560, bar_h=17, label_w=170):
    """items: [(etiqueta, valor, color)] -> barras horizontales SVG."""
    if not items: return '<div class="muted">Sin datos</div>'
    mx = max(v for _, v, _ in items) or 1
    h = len(items) * (bar_h + 6) + 6
    rows = []
    for i, (lab, v, col) in enumerate(items):
        y = 6 + i * (bar_h + 6)
        w = max(2, (width - label_w - 64) * v / mx)
        rows.append(f'<text x="0" y="{y + bar_h - 5}" fill="#cbd5e1" font-size="12">{html.escape(truncate(str(lab), 26))}</text>'
                    f'<rect x="{label_w}" y="{y}" width="{w:.1f}" height="{bar_h}" rx="4" fill="{col}" opacity="0.85">'
                    f'<title>{html.escape(str(lab))}: {v:,}</title></rect>'
                    f'<text x="{label_w + w + 6:.1f}" y="{y + bar_h - 5}" fill="#94a3b8" font-size="11">{v:,}</text>')
    return (f'<svg viewBox="0 0 {width} {h}" width="100%" style="max-width:{width}px" '
            f'xmlns="http://www.w3.org/2000/svg">{"".join(rows)}</svg>')

def _svg_donut(items, size=170):
    """items: [(etiqueta, valor, color)] -> donut SVG con leyenda."""
    items = [(l, v, c) for l, v, c in items if v and v > 0]
    total = sum(v for _, v, _ in items)
    if not total: return '<div class="muted">Sin datos</div>'
    cx = cy = size / 2; R = size / 2 - 6; r = R * 0.6
    parts, ang = [], -math.pi / 2
    for lab, v, col in items:
        a = v / total * 2 * math.pi
        if a >= 2 * math.pi - 1e-6:
            parts.append(f'<circle cx="{cx}" cy="{cy}" r="{(R + r) / 2:.1f}" fill="none" stroke="{col}" stroke-width="{R - r:.1f}"/>')
        else:
            x1, y1 = cx + R * math.cos(ang), cy + R * math.sin(ang)
            x2, y2 = cx + R * math.cos(ang + a), cy + R * math.sin(ang + a)
            x3, y3 = cx + r * math.cos(ang + a), cy + r * math.sin(ang + a)
            x4, y4 = cx + r * math.cos(ang), cy + r * math.sin(ang)
            big = 1 if a > math.pi else 0
            parts.append(f'<path d="M{x1:.1f} {y1:.1f} A{R:.1f} {R:.1f} 0 {big} 1 {x2:.1f} {y2:.1f} '
                         f'L{x3:.1f} {y3:.1f} A{r:.1f} {r:.1f} 0 {big} 0 {x4:.1f} {y4:.1f}Z" fill="{col}" opacity="0.9">'
                         f'<title>{html.escape(str(lab))}: {v:,}</title></path>')
        ang += a
    leg = "".join(f'<circle cx="{size + 12}" cy="{18 + i * 18}" r="5" fill="{c}"/>'
                  f'<text x="{size + 22}" y="{22 + i * 18}" fill="#cbd5e1" font-size="12">{html.escape(str(l))} · {v:,}</text>'
                  for i, (l, v, c) in enumerate(items))
    W = size + 210; H = max(size, 28 + len(items) * 18)
    return (f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" xmlns="http://www.w3.org/2000/svg">'
            f'{"".join(parts)}<text x="{cx}" y="{cy + 5}" fill="#e2e8f0" font-size="18" font-weight="700" text-anchor="middle">{total:,}</text>'
            f'{leg}</svg>')

def _svg_heat(heat, color="#22d3ee"):
    """Mapa de calor día de la semana × hora (UTC)."""
    if not heat: return '<div class="muted">Sin datos</div>'
    mx = max(heat.values()) or 1
    order = [1, 2, 3, 4, 5, 6, 0]; names = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
    cw, ch, lx, ty = 24, 18, 34, 16
    W = lx + 24 * cw + 6; H = ty + 7 * ch + 8
    cells = []
    for ri, dw in enumerate(order):
        cells.append(f'<text x="0" y="{ty + ri * ch + 13}" fill="#94a3b8" font-size="11">{names[ri]}</text>')
        for hh in range(24):
            n = heat.get((dw, hh), 0)
            op = 0.07 + 0.93 * n / mx if n else 0.05
            cells.append(f'<rect x="{lx + hh * cw}" y="{ty + ri * ch}" width="{cw - 2}" height="{ch - 2}" rx="3" '
                         f'fill="{color}" opacity="{op:.2f}"><title>{names[ri]} {hh:02d}h UTC: {n}</title></rect>')
    for hh in range(0, 24, 3):
        cells.append(f'<text x="{lx + hh * cw + 2}" y="11" fill="#7d8fa8" font-size="10">{hh:02d}h</text>')
    return (f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" xmlns="http://www.w3.org/2000/svg">'
            f'{"".join(cells)}</svg>')

def _chart_card(title, inner):
    return f'<div class="chart"><h5>{html.escape(title)}</h5>{inner}</div>'

PANEL_TOKEN = secrets.token_hex(16)     # token de los botones POST (evita el problema de "Origin: null")

_GROUPS_JS = """<script>
var GK='';
function gapply(){var q=(document.getElementById('gfilter').value||'').toLowerCase();
 document.querySelectorAll('.gitem').forEach(function(e){
  var ok=(!GK||e.dataset.kind===GK)&&(!q||e.dataset.name.indexOf(q)>=0);e.style.display=ok?'':'none';});}
function gkind(k){GK=(GK===k)?'':k;
 document.querySelectorAll('.kfilt').forEach(function(b){b.classList.toggle('active',b.dataset.k===GK);});gapply();}
function cfilter(){var q=(document.getElementById('cfilter').value||'').toLowerCase();
 document.querySelectorAll('#ctable tr[data-s]').forEach(function(r){r.style.display=(!q||r.dataset.s.indexOf(q)>=0)?'':'none';});}
var _dirLoaded=false;
function loadNombres(){if(_dirLoaded)return;_dirLoaded=true;
 fetch('/nombres',{cache:'no-store'}).then(function(r){return r.text();}).then(function(t){document.getElementById('dir-body').innerHTML=t;})
 .catch(function(){_dirLoaded=false;document.getElementById('dir-body').textContent='No se pudo cargar el directorio.';});}
function nfilter(){var q=(document.getElementById('nfilter').value||'').toLowerCase();
 document.querySelectorAll('#ntable tr[data-s]').forEach(function(r){r.style.display=(!q||r.dataset.s.indexOf(q)>=0)?'':'none';});}
var _chanLoaded=false;
function loadCanales(){if(_chanLoaded)return;_chanLoaded=true;
 fetch('/canales',{cache:'no-store'}).then(function(r){return r.text();}).then(function(t){document.getElementById('chan-body').innerHTML=t;})
 .catch(function(){_chanLoaded=false;document.getElementById('chan-body').textContent='No se pudo cargar la tabla.';});}
function pickGroup(b){var i=document.getElementById('gscan-name'); if(i){i.value=b.dataset.n; i.scrollIntoView({behavior:'smooth',block:'center'}); i.focus();}}
</script>"""

def _tg_link(anchor="", **params):
    d = {k: v for k, v in params.items() if v not in (None, "", False)}
    return "/telegram" + (("?" + urllib.parse.urlencode(d)) if d else "") + (("#" + anchor) if anchor else "")

def _ha(url):
    return html.escape(url, quote=True)

def _fmt_d(s):
    return (s or "")[:10]

_NAMES_CACHE = {"t": 0.0, "v": None}

def _names_cached():
    if _NAMES_CACHE["v"] is None or time.time() - _NAMES_CACHE["t"] > 15:
        _NAMES_CACHE["v"] = tg_all_group_names(); _NAMES_CACHE["t"] = time.time()
    return _NAMES_CACHE["v"]

def tg_scrape_charts():
    """Datos de los gráficos del scraping (tamaño de canales, años de creación, método usado, escaneos)."""
    c = db_connect()
    try:
        subs = [(r[0], _tg_num(r[1]) or 0) for r in c.execute("SELECT username, subscribers FROM tg_channels WHERE subscribers IS NOT NULL")]
        subs = sorted([x for x in subs if x[1]], key=lambda x: -x[1])[:10]
        created = [(r[0], r[1]) for r in c.execute("SELECT substr(created_at,1,4) y, COUNT(*) FROM tg_channels WHERE created_at IS NOT NULL GROUP BY y ORDER BY y")]
        via = [(r[0], r[1]) for r in c.execute("SELECT COALESCE(via,'—'), COUNT(*) FROM tg_channels WHERE status='ok' GROUP BY 1 ORDER BY 2 DESC")]
        scans = [(r[0], r[1]) for r in c.execute("SELECT substr(started,1,16), nuevos FROM tg_scans ORDER BY id DESC LIMIT 24")][::-1]
    finally:
        c.close()
    return {"subs": subs, "created": created, "via": via, "scans": scans}

def _chan_chips(ch):
    try: cn = json.loads(ch.get("counters") or "{}")
    except Exception: cn = {}
    out = []
    def add(label, val):
        if val not in (None, "", 0):
            out.append('<span class="chip"><b>' + html.escape(label) + '</b> ' + html.escape(str(val)) + '</span>')
    cid = ch.get("channel_id")
    if cid:
        cid = str(cid)
        add("🆔 ID", (cid + " (-100" + cid + ")") if cid.lstrip("-").isdigit() else cid)
    created = _fmt_d(ch.get("created_at"))
    if created: add("📅 Creado", created)
    elif ch.get("first_post_at"): add("📅 Creado", "≥ " + _fmt_d(ch["first_post_at"]) + " (1.ª publicación vista)")
    add("👥 Subs", ch.get("subscribers"))
    for k, lab in (("photos", "🖼 Fotos"), ("videos", "🎞 Vídeos"), ("files", "📁 Archivos"), ("links", "🔗 Enlaces")):
        add(lab, cn.get(k) or cn.get(k[:-1]))
    if ch.get("verified"): add("✔", "verificado")
    if ch.get("handle") and ch["handle"] != ch["username"]: add("🔗 Usuario", "@" + ch["handle"])
    add("Estado", ch.get("status")); add("Vía", ch.get("via")); add("Origen", ch.get("origen"))
    add("💬 Guardados", format(ch.get("n_messages") or 0, ","))
    add("1.ª pub.", _fmt_d(ch.get("first_post_at"))); add("Últ. pub.", _fmt_d(ch.get("last_post_at")))
    add("Revisado", (ch.get("last_checked") or "")[:16].replace("T", " "))
    return "".join(out)

def _chan_card(ch, kcls):
    u = ch["username"]
    desc = (ch.get("description") or "").strip()
    det = ('<details class="msg-more"><summary>Descripción</summary><div class="msg-text">' + html.escape(desc) + '</div></details>') if desc else ""
    ver = '<span class="tag src">✔ verificado</span> ' if ch.get("verified") else ""
    return ('<div class="card chan-card cyber' + kcls + '"><a href="https://t.me/s/' + _ha(_tg_q(u)) + '" target="_blank" '
            'rel="noopener noreferrer nofollow"><b>@' + html.escape(u) + '</b></a> ' + ver +
            '<span class="muted">' + html.escape(truncate(ch.get("title") or "", 140)) + '</span>'
            '<div class="chips">' + _chan_chips(ch) + '</div>' + det + '</div>')

def _group_section(name, live=""):
    """Ficha del grupo dentro del panel único: variantes unidas, canales con metadatos, gráficos, cronología."""
    h = tg_group_history(name)
    disc = None
    if live != "0" and (live == "1" or (not h["total"] and not h["channels"])):
        try: disc = tg_discover(name, force=(live == "1"))
        except Exception as e: disc = {"error": str(e)}
        h = tg_group_history(name)
    kind = _kind_of_name(h["display"])
    color = CYBER_KINDS.get(kind, CYBER_KINDS["otros"])["color"]
    parts = ['<h2>' + kind_tag_html(kind) + html.escape(h["display"]) + ' <span class="muted">· ficha del grupo</span></h2>',
             '<p>' + _scan_group_form(h["display"]) + _scan_group_form(h["display"], True) +
             '<a class="pill" href="/telegram#grupos">✖ Quitar el grupo</a></p>']
    if disc:
        if disc.get("error"):
            parts.append('<div class="notice err">⚠ La búsqueda pasiva falló: ' + html.escape(disc["error"]) + '</div>')
        elif disc.get("omitido"):
            parts.append('<div class="notice">Ya se buscó este grupo en Telegram en las últimas 24 h. Usa 🔄 para repetirlo.</div>')
        else:
            found = ", ".join("@" + html.escape(c["username"]) for c in disc["canales"][:12])
            parts.append('<div class="notice dict">🔎 Búsqueda pasiva: <b>' + str(disc["probados"]) + '</b> canales probados · <b>' +
                         str(disc["encontrados"]) + '</b> con mensajes · <b>' + str(disc["mensajes_nuevos"]) + '</b> mensajes nuevos' +
                         ((" · " + found) if found else "") + '</div>')
    if not h["total"] and not h["channels"] and not h["andromeda"]:
        parts.append('<div class="notice">No se encontraron canales públicos de Telegram con ese nombre. Puede que el grupo no use '
                     'Telegram, que sus canales sean privados o que usen otro nombre de usuario. Prueba con un alias.</div>')
        return "".join(parts)
    names = list(h.get("members") or [])
    have = {c["username"].lower() for c in h["channels"]}
    for c in h["channels"]:
        if c["username"] not in names: names.append(c["username"])
    if names:
        pills = "".join('<span class="pill' + (" ok" if n.lower() in have else "") + '">' + ("✓ " if n.lower() in have else "") +
                        html.escape(n) + '</span>' for n in names[:100])
        parts.append('<h3 class="cyber">Variantes y alias unidos <span class="muted">(' + str(len(names)) +
                     ' · ✓ = tiene canal en la base)</span></h3><div>' + pills + '</div>')
    created = sorted(c["created_at"] for c in h["channels"] if c.get("created_at"))
    parts.append('<p class="muted">' + format(h["total"], ",") + ' mensajes (' + format(h["n_own"], ",") + ' en sus canales) · ' +
                 str(len(h["channels"])) + ' canales · primera aparición <b>' + html.escape((h["first"] or "?")[:10]) +
                 '</b> · última <b>' + html.escape((h["last"] or "?")[:10]) + '</b>' +
                 ((" · canal más antiguo creado <b>" + html.escape(created[0][:10]) + "</b>") if created else "") + '</p>')
    if h["channels"]:
        parts.append('<h3 class="cyber">Canales y metadatos</h3>')
        parts.append("".join(_chan_card(ch, kind_css(kind)) for ch in h["channels"][:60]))
    charts = []
    if h["monthly"]: charts.append(_chart_card("Actividad por mes", _svg_months(h["monthly"], color)))
    for k, lab in (("hashtag", "Hashtags / operaciones"), ("country", "Países mencionados"),
                   ("domain", "Dominios (defang)"), ("ip", "IPs (defang)")):
        vals = h["iocs"].get(k)
        if vals:
            items = [((defang(v) if k in ("ip", "domain") else ("#" + v if k == "hashtag" else v)), n, color) for v, n in vals[:10]]
            charts.append(_chart_card(lab, _svg_hbars(items)))
    if h["comentions"]:
        charts.append(_chart_card("Grupos co-mencionados", _svg_hbars(
            [(gn, n, CYBER_KINDS[_kind_of_name(gn)]["color"]) for _, gn, n in h["comentions"][:10]])))
    if charts: parts.append('<h3 class="cyber">Gráficos del grupo</h3><div class="gcharts">' + "".join(charts) + '</div>')
    if h["events"]:
        parts.append('<h3 class="cyber">Cronología <span class="muted">(creación, renombres, picos, señalamientos)</span></h3>')
        for d, label in h["events"][:80]:
            parts.append('<div class="srcblock cyber' + kind_css(kind) + '"><div class="t">' + html.escape((d or "?")[:10]) +
                         ' · ' + html.escape(label) + '</div></div>')
    if h["iocs"].get("cve"):
        parts.append('<h3 class="cyber">CVE</h3><div>' + "".join('<span class="pill">' + html.escape(v) + ' · ' + str(n) + '</span>' for v, n in h["iocs"]["cve"]) + '</div>')
    if h["comentions"]:
        parts.append('<h3 class="cyber">Ir a grupos co-mencionados</h3><div>' + "".join(
            '<a class="pill k-' + _kind_of_name(gn) + '" href="' + _ha(_tg_link("ficha", grupo=gn)) + '">' + html.escape(gn) + ' · ' + str(n) + '</a>'
            for _, gn, n in h["comentions"]) + '</div>')
    if h["discovered"]:
        parts.append('<h3 class="cyber">Canales citados en mensajes <span class="muted">(aún sin revisar)</span></h3><div>' + "".join(
            '<a class="pill" href="https://t.me/s/' + _ha(u) + '" target="_blank" rel="noopener noreferrer nofollow">@' + html.escape(u) +
            ' · ' + str(n) + ' citas</a>' for u, n, _ in h["discovered"]) + '</div>')
    if h["andromeda"]:
        parts.append('<h3 class="cyber">Andrómeda <span class="muted">(solo lectura)</span></h3>')
        for fn, d in h["andromeda"].items():
            parts.append('<div class="card cyber"><b>' + html.escape(fn) + '</b> <span class="tag src">' + str(d["n"]) + ' registros</span>'
                         '<span class="tag">' + str(d["n_ips"]) + ' IPs</span><div class="muted">' +
                         html.escape(", ".join(defang(i) for i in d["ips"][:15])) + '</div></div>')
    if h["other_sources"]:
        parts.append('<h3 class="cyber">Otras fuentes del toolkit</h3>')
        for o in h["other_sources"]:
            parts.append('<div class="muted">' + html.escape(SOURCES.get(o["source"], Source()).name) + ' · ' + str(o["n"]) +
                         ' evidencias · desde ' + html.escape((o["first"] or "")[:10]) + '</div>')
        if h["entity"]: parts.append('<p><a class="pill" href="/e/' + str(h["entity"]["id"]) + '">Ver ficha de entidad</a></p>')
    if not h["known"]:
        parts.append('<div class="notice">Los canales hallados por nombre pueden ser imitaciones: verifica el canal antes de atribuir nada.</div>')
    return "".join(parts)

def _groups_section():
    allg = _names_cached()
    dl = "".join('<option value="' + _ha(n) + '">' for n in _all_names_for_datalist())
    by_kind = {}
    for g in allg: by_kind.setdefault(g["kind"], []).append(g)
    opts = []
    for k, meta in CYBER_KINDS.items():
        if k not in by_kind: continue
        inner = "".join('<option value="' + _ha(g["display"]) + '">' + html.escape(g["display"]) +
                        ((" · " + format(g["propios"] + g["menciones"], ",") + " msgs") if g["propios"] + g["menciones"] else "") + '</option>'
                        for g in sorted(by_kind[k], key=lambda x: x["display"].lower()))
        opts.append('<optgroup label="' + html.escape(meta["label"]) + ' (' + str(len(by_kind[k])) + ')">' + inner + '</optgroup>')
    form = ('<form class="searchbar" method="get" action="/telegram#ficha">'
            '<input name="grupo" list="grupos-dl" placeholder="Escribe o elige un grupo: KillNet, NoName057(16), DarkStorm…" autocomplete="off">'
            '<datalist id="grupos-dl">' + dl + '</datalist><button>Ver ficha</button></form>')
    picker = ('<div class="gpick"><span class="muted">O elige de la lista:</span>'
              '<select class="gsel" onchange="if(this.value)location.href=\'/telegram?grupo=\'+encodeURIComponent(this.value)+\'#ficha\'">'
              '<option value="">— ' + str(len(allg)) + ' grupos conocidos —</option>' + "".join(opts) + '</select></div>')
    note = ('<div class="notice dict">🔎 Si buscas un nombre que <b>no está en la lista</b>, se prueban las variantes de ese nombre '
            'como canal público de Telegram (lectura pasiva, sin cuenta ni unirse). Los canales privados no se pueden leer.</div>')
    chips = "".join('<button type="button" class="kind-chip k-' + k + ' kfilt" data-k="' + k + '" onclick="gkind(\'' + k + '\')">'
                    '<span class="dot"></span>' + html.escape(meta["label"]) + ' · ' + str(len(by_kind[k])) + '</button>'
                    for k, meta in CYBER_KINDS.items() if k in by_kind)
    items = "".join('<a class="pill k-' + g["kind"] + ' gitem" data-kind="' + g["kind"] + '" data-name="' + _ha(g["display"].lower()) +
                    '" href="' + _ha(_tg_link("ficha", grupo=g["display"])) + '">' + html.escape(g["display"]) +
                    (("<small>" + format(g["propios"] + g["menciones"], ",") + "</small>") if g["propios"] + g["menciones"] else "") + '</a>'
                    for g in allg)
    return ('<h3 class="cyber">🕰️ Grupos</h3>' + form + picker + note + _clear_form(
            "tg_grupos", "🗑 Limpiar grupos",
            "¿Limpiar GRUPOS?\n\nSe borran las menciones de grupos en los mensajes, los canales descubiertos y las búsquedas pasivas de grupos.\n"
            "NO se borran mensajes, canales ni IOCs.", back="/telegram#grupos") +
            '<input id="gfilter" class="gfilterbox" placeholder="Filtrar la lista…" oninput="gapply()" autocomplete="off">'
            '<div class="kind-legend">' + chips + '</div><div class="gitems">' + items + '</div>' + _dir_details())

def tg_channels_fragment():
    c = db_connect()
    try:
        chans = [dict(r) for r in c.execute(
            "SELECT username, group_name, status, n_messages, subscribers, title, channel_id, created_at, first_post_at, "
            "last_post_at, counters, verified, via, origen FROM tg_channels ORDER BY n_messages DESC, username")]
    finally:
        c.close()
    rows = []
    for r in chans:
        try: cn = json.loads(r.get("counters") or "{}")
        except Exception: cn = {}
        g = r.get("group_name")
        glink = ('<a href="' + _ha(_tg_link("ficha", grupo=g)) + '">' + html.escape(g) + '</a>') if g else "—"
        created = _fmt_d(r.get("created_at")) or (("≥" + _fmt_d(r.get("first_post_at"))) if r.get("first_post_at") else "")
        search = " ".join([r["username"], g or "", r.get("title") or "", r.get("status") or "", r.get("via") or ""]).lower()
        rows.append('<tr data-s="' + _ha(search) + '"><td><a href="https://t.me/s/' + _ha(_tg_q(r["username"])) +
                    '" target="_blank" rel="noopener noreferrer nofollow">@' + html.escape(r["username"]) + '</a>' +
                    (" ✔" if r.get("verified") else "") + '</td><td>' + glink + '</td><td>' + html.escape(str(r.get("channel_id") or "")) +
                    '</td><td>' + html.escape(created) + '</td><td>' + html.escape(_fmt_d(r.get("last_post_at"))) + '</td><td>' +
                    html.escape(r.get("subscribers") or "") + '</td><td>' + html.escape(str(cn.get("photos") or "")) + '</td><td>' +
                    html.escape(str(cn.get("videos") or "")) + '</td><td>' + html.escape(str(cn.get("files") or "")) + '</td><td>' +
                    html.escape(str(cn.get("links") or "")) + '</td><td>' + html.escape(r["status"]) + '</td><td>' +
                    html.escape((r.get("via") or "") + ((" · " + r["origen"]) if r.get("origen") else "")) + '</td><td>' + format(r["n_messages"] or 0, ",") + '</td><td>' +
                    html.escape(truncate(r.get("title") or "", 40)) + '</td></tr>')
    head = ('<tr><th>Canal</th><th>Grupo</th><th>ID</th><th>Creado</th><th>Últ. pub.</th><th>Subs</th><th>🖼</th><th>🎞</th>'
            '<th>📁</th><th>🔗</th><th>Estado</th><th>Vía</th><th>Msgs</th><th>Título</th></tr>')
    return ('<p class="muted">' + format(len(chans), ",") + ' canales registrados (pasa el ratón por los campos; el filtro busca en nombre, grupo, '
            'título, estado y vía).</p>'
            '<input id="cfilter" class="gfilterbox" placeholder="Filtrar canales (nombre, grupo, estado, vía)…" oninput="cfilter()" autocomplete="off">'
            '<div style="overflow:auto;max-height:560px"><table class="gtable" id="ctable">' + head + "".join(rows) + '</table></div>')

def _channels_section():
    """Sección Canales: la tabla (1.000+ filas) se carga solo al abrirla, para que el panel pese poco y no caliente el equipo."""
    n = tg_stats()["canales"]
    return ('<h3 class="cyber">📡 Canales (' + format(n, ",") + ')</h3>' + _clear_form(
            "tg_canales", "🗑 Limpiar canales",
            "¿Borrar TODOS los canales (" + format(n, ",") + ")?\n\nSe borran canales, metadatos y eventos.\nNO se borran mensajes ni IOCs.\n"
            "Se vuelven a cargar desde tg_channels.txt en el próximo escaneo.", back="/telegram#canales") +
            '<details class="gdet" id="chan-det" ontoggle="if(this.open)loadCanales()"><summary>Ver la tabla de canales con metadatos '
            '(ID, creación, suscriptores, estado, vía, origen)</summary><div id="chan-body" class="muted">Cargando…</div></details>')

_SCRIPT_RANGES = (("zh", ((0x4E00, 0x9FFF), (0x3400, 0x4DBF), (0xF900, 0xFAFF))), ("ja", ((0x3040, 0x30FF),)),
                  ("ko", ((0xAC00, 0xD7AF), (0x1100, 0x11FF))), ("ru", ((0x0400, 0x052F),)),
                  ("ar", ((0x0600, 0x06FF), (0x0750, 0x077F), (0xFB50, 0xFDFF), (0xFE70, 0xFEFF))),
                  ("he", ((0x0590, 0x05FF),)), ("th", ((0x0E00, 0x0E7F),)), ("hi", ((0x0900, 0x097F),)))
_SCRIPT_LABEL = {"zh": "中文 Chino", "ja": "日本語 Japonés", "ko": "한국어 Coreano", "ru": "Русский Ruso (cirílico)",
                 "ar": "العربية Árabe/persa", "he": "עברית Hebreo", "th": "ไทย Tailandés", "hi": "हिन्दी Hindi"}

def _text_script(text, min_ratio=0.15):
    """Alfabeto dominante si NO es latino ('zh', 'ru', 'ar'…), o '' si el texto es latino/sin letras."""
    if not text: return ""
    counts, letters = {}, 0
    for ch in text[:3000]:
        if not ch.isalpha(): continue
        letters += 1
        o = ord(ch)
        if o < 0x250: continue
        for code, rngs in _SCRIPT_RANGES:
            if any(a <= o <= b for a, b in rngs):
                counts[code] = counts.get(code, 0) + 1; break
    if not letters or not counts: return ""
    if counts.get("ja"): counts["ja"] += counts.pop("zh", 0)        # kanji + kana = japonés
    code, n = max(counts.items(), key=lambda kv: kv[1])
    return code if n / letters >= min_ratio else ""

_FEED_JS = r"""<script>
function _trShow(card,out,target){
  if(card.querySelector('.translated'))return;
  const div=document.createElement('div'); div.className='translated';
  div.innerHTML='<span class="lbl">🌐 '+escHtml(target.toUpperCase())+'</span>'+escHtml(out);
  const anchor=card.querySelector('.msg-text'); if(anchor) anchor.after(div);
  card.classList.add('is-translated');
}
async function trMsg(btn){
  if(btn.classList.contains('done')||btn.classList.contains('loading'))return;
  if(!_tradConsent())return;
  const card=btn.closest('.msg-card'); const target=_TradLangs.target;
  btn.classList.add('loading'); btn.textContent='…';
  try{
    const out=await traducirTexto(card.dataset.full,target);
    _trShow(card,out,target);
    btn.classList.remove('loading'); btn.classList.add('done'); btn.textContent='✓ traducido';
  }catch(e){btn.classList.remove('loading'); btn.textContent='⚠ error'; setTimeout(function(){btn.textContent='🌐 Traducir';},2500);}
}
/* ---- traducción automática de la página (v1.20.0) ---- */
const _AutoTr={running:false};
function _msgNeedsTr(card,target){
  const txt=(card.dataset.full||'').trim();
  if(!txt||card.dataset.tr)return false;
  if(card.dataset.script)return true;                       /* alfabeto no latino: siempre */
  const l=detectLang(txt);
  if(l===target)return false;
  if(target==='es'&&l==='en')return false;                                 /* el inglés ya se entiende */
  if(l==='?')return txt.split(' ').length>=5&&txt.length>=25;
  return true;
}
async function trPage(force){
  if(_AutoTr.running)return;
  const sw=document.getElementById('autotr-on'), st=document.getElementById('autotr-status');
  const target=_TradLangs.target;
  const cards=[].slice.call(document.querySelectorAll('.msg-card')).filter(function(c){return _msgNeedsTr(c,target);});
  if(!cards.length){ if(st)st.textContent='Nada que traducir en esta página.'; return; }
  _AutoTr.running=true; let i=0, done=0, fail=0;
  const stop=function(){return !force&&sw&&!sw.checked;};
  async function worker(){
    while(i<cards.length&&!stop()){
      const c=cards[i++]; c.dataset.tr='1';
      try{
        const out=await traducirTexto(c.dataset.full,target);
        if(out&&out.trim()!==c.dataset.full.trim()){
          _trShow(c,out,target);
          const b=c.querySelector('.trad'); if(b){b.classList.add('done'); b.textContent='✓ traducido';}
        }
      }catch(e){fail++; c.dataset.tr='';}
      done++; if(st)st.textContent='🌐 Traduciendo… '+done+'/'+cards.length+(fail?' ('+fail+' con error)':'');
    }
  }
  await Promise.all([worker(),worker(),worker()]);
  _AutoTr.running=false;
  if(st)st.textContent=fail?('Listo, pero '+fail+' no se pudieron traducir (límite de Google; reintenta en un momento).'):'✓ Página traducida ('+done+').';
}
(function(){
  function init(){
    const sw=document.getElementById('autotr-on'); if(!sw)return;
    const now=document.getElementById('autotr-now'), tgt=document.getElementById('autotr-target');
    function syncTarget(){ if(tgt)tgt.textContent=_TradLangs.target.toUpperCase(); }
    syncTarget();
    [].forEach.call(document.querySelectorAll('.lang-switch button'),function(b){b.addEventListener('click',function(){setTimeout(syncTarget,0);});});
    let pref=false, ok=false;
    try{pref=localStorage.getItem('osint-autotr')!=='0';}catch(e){pref=true;}
    sw.checked=pref;                /* automático por defecto; se apaga con el interruptor */
    sw.addEventListener('change',function(){
      if(sw.checked){
        if(!_tradConsent()){sw.checked=false; return;}
        try{localStorage.setItem('osint-autotr','1');}catch(e){}
        trPage(false);
      }else{ try{localStorage.setItem('osint-autotr','0');}catch(e){} }
    });
    if(now)now.addEventListener('click',function(){ if(_tradConsent())trPage(true); });
    document.addEventListener('osint-lang',function(){          /* cambió ES/EN/PT: se vuelve a traducir a ese idioma */
      [].forEach.call(document.querySelectorAll('.msg-card'),function(c){
        var t=c.querySelector('.translated'); if(t)t.remove(); c.classList.remove('is-translated'); delete c.dataset.tr;
        var b=c.querySelector('.trad'); if(b){b.classList.remove('done','loading'); b.textContent='🌐 Traducir';}});
      syncTarget(); if(sw.checked)trPage(false);
    });
    if(sw.checked)trPage(false);
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init); else init();
})();
</script>"""

def _msg_card(r):
    label, color, icon = MSG_TIPOS.get(r["tipo"], MSG_TIPOS["ataque"])
    fecha = (r["posted_at"] or "")[:19].replace("T", " ") or "??"
    flags = ("<span class='msg-flag' title='Amenaza de salud'>🏥</span>" if r["salud"] else "") + \
            ("<span class='msg-flag' title='Amenaza de energía'>⚡</span>" if r["energia"] else "")
    gtags = "".join(f'<a class="tag k-grupos" href="/telegram?grupo={urllib.parse.quote(g)}#ficha">{html.escape(g)}</a>' for g in r["grupos"][:6])
    meta = (f'📢 <a href="https://t.me/s/{html.escape(r["channel"])}" target="_blank" rel="noopener noreferrer nofollow">@{html.escape(r["channel"])}</a>'
            + (f' · 👁 {r["views"]:,}' if r.get("views") else "")
            + (f' · ↪ {html.escape(r["fwd_from"])}' if r.get("fwd_from") else ""))
    text = (r.get("text") or "").strip()
    scr = _text_script(text)
    lbadge = (f'<span class="lang-badge" title="Alfabeto detectado: no es español ni inglés">🈶 {html.escape(_SCRIPT_LABEL.get(scr, scr))}</span>' if scr else "")
    sattr = (f' data-script="{scr}"' if scr else "")
    if len(text) > 700:
        body = (f'<div class="msg-text">{html.escape(text[:700])}…</div>'
                f'<details class="msg-more"><summary>Ver mensaje completo</summary><div class="msg-text">{html.escape(text)}</div></details>')
    else:
        body = f'<div class="msg-text">{html.escape(text) if text else "<i>(sin texto: imagen, vídeo o archivo)</i>"}</div>'
    io_ = r.get("iocs") or {}
    pills = []
    for ip in io_.get("ip", [])[:6]: pills.append(f'<span class="pill ip">{html.escape(defang(ip))}</span>')
    for d in io_.get("domain", [])[:6]: pills.append(f'<span class="pill">{html.escape(defang(d))}</span>')
    for v in io_.get("cve", [])[:4]: pills.append(f'<span class="pill">{html.escape(v)}</span>')
    for h in io_.get("hashtag", [])[:6]: pills.append(f'<span class="pill">#{html.escape(h)}</span>')
    pal = (r.get("pal") or {}).get("salud", []) + (r.get("pal") or {}).get("energia", [])
    kw = f'<div class="msg-kw">⚑ {html.escape(", ".join(pal[:6]))}</div>' if pal else ""
    url = safe_url(r.get("url"))
    link = (f'<a href="{html.escape(url, quote=True)}" target="_blank" rel="noopener noreferrer nofollow">🔗 Ver en Telegram</a>' if url else "")
    return (f'<div class="msg-card" style="border-left-color:{color}"{sattr} data-full="{html.escape(text[:3000], quote=True)}">'
            f'<div class="msg-head"><span class="msg-date">{html.escape(fecha)}</span> '
            f'<span class="msg-badge" style="background:{color}22;color:{color};border-color:{color}77">{icon} {html.escape(label)}</span>'
            f'{flags}{lbadge}{gtags}</div><div class="msg-meta">{meta}</div>{body}{kw}'
            f'<div class="msg-iocs">{"".join(pills)}</div>'
            f'<div class="msg-foot">{link} <button type="button" class="trad" onclick="trMsg(this)">🌐 Traducir</button> ' +
            _clear_form("msg_item", "🗑", "¿Borrar este mensaje de la base?\n(Sus IOCs se conservan.)", back="/telegram#mensajes", mini=True, id=r["id"]) +
            '</div></div>')

def feed_filters_from_qs(qs):
    g = lambda k: (qs.get(k, [""])[0] or "").strip()
    days = g("dias")
    return {"grupo": g("grupo"), "canal": g("canal").lstrip("@"), "tipo": g("tipo") if g("tipo") in MSG_TIPOS else "",
            "q": g("q"), "days": int(days) if days.isdigit() and int(days) > 0 else None,
            "salud": g("salud") == "1", "energia": g("energia") == "1",
            "idioma": g("idioma") if g("idioma") in _LANG_FILTERS else ""}

def _feed_qs(f, page=None):
    d = {k: v for k, v in (("grupo", f.get("grupo")), ("canal", f.get("canal")), ("tipo", f.get("tipo")),
                           ("q", f.get("q")), ("dias", f.get("days")), ("idioma", f.get("idioma"))) if v}
    if f.get("salud"): d["salud"] = "1"
    if f.get("energia"): d["energia"] = "1"
    if page and page > 1: d["page"] = page
    return urllib.parse.urlencode(d)

def _charts_section(f, st):
    """Todos los gráficos del scraping juntos (filtrados por los filtros de mensajes)."""
    charts = []
    sc = tg_scrape_charts()
    if st["por_dia"]: charts.append(_chart_card("Mensajes por día (últimos 90 días)", _svg_months(st["por_dia"], "#22d3ee", "día")))
    if st["por_tipo"]:
        charts.append(_chart_card("Por tipo de ataque", _svg_hbars(
            [(MSG_TIPOS.get(t, MSG_TIPOS["ataque"])[0], n, MSG_TIPOS.get(t, MSG_TIPOS["ataque"])[1]) for t, n in st["por_tipo"]])))
    if st["por_grupo"]:
        charts.append(_chart_card("Top grupos", _svg_hbars([(g, n, CYBER_KINDS[_kind_of_name(g)]["color"]) for g, n in st["por_grupo"][:10]])))
    if st["por_canal"]:
        charts.append(_chart_card("Top canales", _svg_hbars([("@" + ch, n, "#a78bfa") for ch, n in st["por_canal"]])))
    if st["heat"]: charts.append(_chart_card("Día de la semana × hora (UTC)", _svg_heat(st["heat"], "#22d3ee")))
    allg = _names_cached()
    agg = {}
    for g in allg:
        if g["propios"] + g["menciones"] > 0: agg[g["kind"]] = agg.get(g["kind"], 0) + g["propios"] + g["menciones"]
    if agg:
        charts.append(_chart_card("Actividad por tipo de grupo", _svg_donut(
            [(CYBER_KINDS[k]["label"], v, CYBER_KINDS[k]["color"]) for k, v in agg.items()])))
    stt = tg_stats()
    col = {"ok": "#34d399", "sin_preview": "#facc15", "vacio": "#94a3b8", "inactivo": "#fb923c", "invitacion": "#c084fc", "error": "#ef4444", "pendiente": "#60a5fa"}
    if stt["por_estado"]:
        charts.append(_chart_card("Estado de los canales", _svg_donut([(k, v, col.get(k, "#94a3b8")) for k, v in stt["por_estado"].items()])))
    if sc["via"]:
        vc = {"json": "#22d3ee", "directo": "#34d399", "rss": "#fb923c"}
        charts.append(_chart_card("Método de scraping usado (Andrómeda)", _svg_donut([(k, v, vc.get(k, "#94a3b8")) for k, v in sc["via"]])))
    if sc["subs"]: charts.append(_chart_card("Canales más grandes (suscriptores)", _svg_hbars([("@" + u, n, "#60a5fa") for u, n in sc["subs"]])))
    if sc["created"]: charts.append(_chart_card("Canales por año de creación", _svg_months(sc["created"], "#c084fc", "año")))
    if sc["scans"]: charts.append(_chart_card("Mensajes nuevos por escaneo", _svg_months(sc["scans"], "#34d399", "escaneo")))
    gc = tg_global_charts()
    if gc["monthly"]: charts.append(_chart_card("Mensajes por mes (toda la base)", _svg_months(gc["monthly"], "#22d3ee")))
    if gc["countries"]: charts.append(_chart_card("Países más mencionados", _svg_hbars([(k, v, "#a78bfa") for k, v in gc["countries"]])))
    if gc["hashtags"]: charts.append(_chart_card("Hashtags / operaciones", _svg_hbars([("#" + k, v, "#fb923c") for k, v in gc["hashtags"]])))
    if gc["domains"]: charts.append(_chart_card("Dominios más citados (defang)", _svg_hbars([(defang(k), v, "#22d3ee") for k, v in gc["domains"]])))
    if not charts:
        return ('<h3 class="cyber">📊 Gráficos</h3><div class="notice">Aún no hay datos. Pulsa <b>▶ Escanear todos los canales</b> '
                'arriba y los gráficos aparecerán aquí.</div>')
    return '<h3 class="cyber">📊 Gráficos del scraping</h3><div class="gcharts">' + "".join(charts) + '</div>'

def _feed_section(f, st, page, extra=None, per_page=30):
    pages = max(1, (st["total"] + per_page - 1) // per_page)
    page = max(1, min(page, pages))
    rows, total = tg_feed_query(f, per_page, (page - 1) * per_page)
    tipos = '<option value="">Todos los tipos</option>' + "".join(
        '<option value="' + k + '"' + (" selected" if f.get("tipo") == k else "") + '>' + html.escape(v[0]) + '</option>' for k, v in MSG_TIPOS.items())
    dias = "".join('<option value="' + v + '"' + (" selected" if str(f.get("days") or "") == v else "") + '>' + lbl + '</option>'
                   for v, lbl in (("", "Todo el historial"), ("1", "Último día"), ("7", "7 días"), ("30", "30 días"),
                                  ("60", "60 días"), ("90", "90 días"), ("365", "1 año")))
    dl = "".join('<option value="' + _ha(g["display"]) + '">' for g in _names_cached())
    idiomas = '<option value="">Todos los idiomas</option>' + "".join(
        '<option value="' + k + '"' + (" selected" if f.get("idioma") == k else "") + '>' + html.escape(v[0]) + '</option>' for k, v in _LANG_FILTERS.items())
    form = ('<form class="hist-filters" method="get" action="/telegram#mensajes">'
            '<input name="q" value="' + _ha(f.get("q") or "") + '" placeholder="Buscar en los mensajes…" autocomplete="off">'
            '<input name="grupo" list="grupos-dl2" value="' + _ha(f.get("grupo") or "") + '" placeholder="Grupo" autocomplete="off" style="max-width:200px">'
            '<datalist id="grupos-dl2">' + dl + '</datalist>'
            '<input name="canal" value="' + _ha(f.get("canal") or "") + '" placeholder="@canal" autocomplete="off" style="max-width:160px">'
            '<select name="tipo">' + tipos + '</select><select name="idioma" title="Filtrar por alfabeto">' + idiomas + '</select><select name="dias">' + dias + '</select>'
            '<label class="muted"><input type="checkbox" name="salud" value="1"' + (" checked" if f.get("salud") else "") + ' style="flex:none;min-width:0"> 🏥</label>'
            '<label class="muted"><input type="checkbox" name="energia" value="1"' + (" checked" if f.get("energia") else "") + ' style="flex:none;min-width:0"> ⚡</label>' + _hidden_inputs(extra or {}) +
            '<button>Filtrar</button></form>')
    qs = _feed_qs(f)
    stats = ('<div class="fstats">'
             '<div class="fstat t"><h2>' + format(st["total"], ",") + '</h2><p>Total</p></div>'
             '<div class="fstat d"><h2>' + format(st["hoy"], ",") + '</h2><p>Hoy</p></div>'
             '<div class="fstat m1"><h2>' + format(st["ultimos30"], ",") + '</h2><p>30 días</p></div>'
             '<div class="fstat m2"><h2>' + format(st["ultimos60"], ",") + '</h2><p>60 días</p></div></div>')
    head = ('<h3 class="cyber">💬 Mensajes</h3><p class="muted">Lo que publican los canales, clasificado con las reglas de Andrómeda. '
            '<a class="pill" href="/api/mensajes?' + html.escape(qs) + '">JSON</a> <a class="pill" href="/mensajes.csv?' + html.escape(qs) + '">CSV</a> '
            '<a class="pill trexp" data-base="/api/mensajes?' + html.escape(qs) + '" href="/api/mensajes?' + html.escape(qs) + '&lang=es&traducir=1" title="Incluye la traducción de lo que está en otro alfabeto">JSON traducido</a> '
            '<a class="pill trexp" data-base="/mensajes.csv?' + html.escape(qs) + '" href="/mensajes.csv?' + html.escape(qs) + '&lang=es&traducir=1" title="Incluye la traducción de lo que está en otro alfabeto">CSV traducido</a> ' +
            _clear_form("tg_mensajes", "🗑 Limpiar mensajes (" + format(tg_stats()["mensajes"], ",") + ")",
                        "¿Borrar TODOS los mensajes (" + format(tg_stats()["mensajes"], ",") + ")?\n\nSe borran los mensajes, su clasificación y sus menciones de grupos.\n"
                        "NO se borran IOCs, canales ni escaneos.\nEl próximo escaneo volverá a leer los canales.") + '</p>')
    n_foreign = sum(1 for r in rows if _text_script(r.get("text")))
    toolbar = ('<div class="autotr" id="autotr"><label class="autotr-sw"><input type="checkbox" id="autotr-on"> 🌐 Traducir automáticamente '
               'lo que no esté en español/inglés</label>'
               '<span class="muted">a <b id="autotr-target">ES</b> (cámbialo con ES / EN arriba)</span>'
               '<button type="button" class="trad" id="autotr-now">Traducir esta página ahora</button>'
               '<span class="muted" id="autotr-status">' + (str(n_foreign) + ' mensajes de esta página están en otro alfabeto (chino, ruso, árabe…)'
                                                          if n_foreign else 'Ningún mensaje de esta página usa otro alfabeto') + '</span>'
               '<small class="muted">⚠ El texto se envía a Google Translate (MyMemory de respaldo). No lo uses con material sensible.</small></div>')
    if rows: cards = '<div class="msg-grid">' + "".join(_msg_card(r) for r in rows) + '</div>'
    else: cards = ('<div class="notice">Sin mensajes con esos filtros. Si aún no has escaneado, pulsa <b>▶ Escanear todos los canales</b> arriba.</div>')
    def pl(p): return html.escape(_tg_link("mensajes", **dict(list(urllib.parse.parse_qsl(qs)) + list((extra or {}).items()), page=p if p > 1 else "")), quote=True)
    pag = ['<div class="pagination">']
    if page > 1: pag.append('<a href="' + pl(page - 1) + '">« Ant</a>')
    for p in range(max(1, page - 2), min(pages, page + 2) + 1):
        pag.append('<span class="cur">' + str(p) + '</span>' if p == page else '<a href="' + pl(p) + '">' + str(p) + '</a>')
    if page < pages: pag.append('<a href="' + pl(page + 1) + '">Sig »</a>')
    pag.append('</div>')
    return (head + stats + toolbar + form + cards + "".join(pag) +
            '<p class="muted">' + format(total, ",") + ' mensajes · página ' + str(page) + ' de ' + str(pages) + '</p>')

_IOC_JS = """<script>
function copyIoc(b){var v=b.dataset.v;
 function ok(){var t=b.textContent;b.textContent='✓';setTimeout(function(){b.textContent=t;},1200);}
 if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(v).then(ok);}
 else{var a=document.createElement('textarea');a.value=v;document.body.appendChild(a);a.select();try{document.execCommand('copy');ok();}catch(e){}document.body.removeChild(a);}}
</script>"""

def _hidden_inputs(d):
    return "".join('<input type="hidden" name="' + html.escape(k, quote=True) + '" value="' + html.escape(str(v), quote=True) + '">'
                   for k, v in d.items() if v not in (None, "", False))

def _iocs_section(f, ioc, page, per_page=50):
    st = tg_ioc_stats(f)
    rows, total = tg_ioc_query(f, ioc, per_page, (max(1, page) - 1) * per_page)
    pages = max(1, (total + per_page - 1) // per_page)
    page = max(1, min(page, pages))
    if page != max(1, page) or (page - 1) * per_page != (max(1, page) - 1) * per_page:
        rows, total = tg_ioc_query(f, ioc, per_page, (page - 1) * per_page)
    tipos = [("", "Todos"), ("ip", "IPs"), ("domain", "Dominios"), ("url", "URLs"), ("hash", "Hashes"), ("email", "Emails"), ("cve", "CVE")]
    opts = "".join('<option value="' + v + '"' + (" selected" if ioc.get("tipo") == v else "") + '>' + lbl + '</option>' for v, lbl in tipos)
    carry = dict(urllib.parse.parse_qsl(_feed_qs(f)))
    form = ('<form class="hist-filters" method="get" action="/telegram#iocs">' + _hidden_inputs(carry) +
            '<input name="ioc_q" value="' + _ha(ioc.get("q") or "") + '" placeholder="Buscar IOC (IP, dominio, hash…)" autocomplete="off">'
            '<select name="ioc_tipo">' + opts + '</select>'
            '<label class="muted"><input type="checkbox" name="c2" value="1"' + (" checked" if ioc.get("c2") else "") +
            ' style="flex:none;min-width:0"> 🔴 solo C2</label><button>Filtrar</button></form>')
    base_q = dict(carry); base_q.update(_ioc_qs(ioc))
    exp = ("?" + html.escape(urllib.parse.urlencode(base_q))) if base_q else ""
    head = ('<h3 class="cyber">🧬 IOCs y C2</h3><p class="muted">Indicadores extraídos de los mensajes (los de red salen "defanged"; el botón copia el valor real). '
            '🔴 C2 = el mensaje habla de comando y control, loader, beacon, botnet… '
            '<a class="pill" href="/api/iocs' + exp + '">JSON</a> <a class="pill" href="/iocs.csv' + exp + '">CSV</a> '
            '<a class="pill" href="/iocs.txt' + exp + '">Lista TXT</a> ' +
            _clear_form("tg_iocs", "🗑 Limpiar IOCs (" + format(tg_stats()["iocs"], ",") + ")",
                        "¿Borrar TODOS los IOCs y C2 (" + format(tg_stats()["iocs"], ",") + " registros)?\n\nSolo se borra esta sección.\n"
                        "Los mensajes y los canales se conservan.", back="/telegram#iocs") + '</p>')
    kp = dict(st["por_tipo"])
    def kpi(cls, val, lab): return '<div class="fstat ' + cls + '"><h2>' + format(val, ",") + '</h2><p>' + lab + '</p></div>'
    stats = ('<div class="fstats">' + kpi("t", kp.get("ip", 0), "IPs") + kpi("d", kp.get("domain", 0), "Dominios") +
             kpi("m1", st["c2_total"], "🔴 C2 candidatos") +
             kpi("m2", kp.get("md5", 0) + kp.get("sha1", 0) + kp.get("sha256", 0), "Hashes") + '</div>')
    charts = []
    if st["por_tipo"]:
        pal = {"ip": "#ffaa00", "domain": "#22d3ee", "url": "#a78bfa", "md5": "#f472b6", "sha1": "#fb7185", "sha256": "#ef4444",
               "email": "#34d399", "cve": "#facc15"}
        charts.append(_chart_card("IOCs únicos por tipo", _svg_donut([(k, v, pal.get(k, "#94a3b8")) for k, v in st["por_tipo"]])))
    if st["top"]: charts.append(_chart_card("IPs y dominios más citados (defang)", _svg_hbars([(_defang_ioc(k, v), n, "#ffaa00" if k == "ip" else "#22d3ee") for k, v, n in st["top"]])))
    if st["c2_grupo"]: charts.append(_chart_card("🔴 C2 candidatos por grupo", _svg_hbars([(g, n, "#ef4444") for g, n in st["c2_grupo"]])))
    if st["por_mes"]: charts.append(_chart_card("IOCs nuevos por mes (primera vez visto)", _svg_months(st["por_mes"], "#ffaa00")))
    charts_html = ('<div class="gcharts">' + "".join(charts) + '</div>') if charts else ""
    trs = []
    for r in rows:
        k = r["kind"]; v = r["value"]
        c2b = ('<span class="tag sanc" title="' + _ha(r["ctx"] or "") + '">🔴 C2</span> ') if r["c2"] else ""
        reps = "".join('<span class="tag src">' + html.escape(x) + '</span>' for x in r["rep"])
        gl = " ".join('<a class="pill k-grupos" href="' + _ha(_tg_link("ficha", grupo=g)) + '">' + html.escape(g) + ' · ' + str(n) + '</a>'
                      for g, n in r["grupos"] if g != "—") or "—"
        ch = ", ".join("@" + html.escape(c) for c, _n in r["canales"])
        msg = ('<a href="' + _ha(r["url"]) + '" target="_blank" rel="noopener noreferrer nofollow">🔗</a>') if safe_url(r.get("url")) else ""
        trs.append('<tr><td>' + html.escape(k) + '</td><td><code>' + html.escape(_defang_ioc(k, v)) + '</code> '
                   '<button type="button" class="chip" data-v="' + _ha(v) + '" onclick="copyIoc(this)" title="Copiar el valor real">Copiar</button></td>'
                   '<td>' + c2b + reps + '</td><td>' + str(r["n"]) + '</td><td>' + gl + '</td><td>' + ch + '</td>'
                   '<td>' + html.escape(_fmt_d(r["first"])) + '</td><td>' + html.escape(_fmt_d(r["last"])) + '</td><td>' + msg + ' ' +
                   _clear_form("ioc_item", "ð", "¿Borrar este IOC?\n" + _defang_ioc(k, v), back="/telegram#iocs", mini=True, kind=k, value=v) + '</td></tr>')
    if trs:
        table = ('<div style="overflow-x:auto"><table class="gtable"><tr><th>Tipo</th><th>IOC</th><th>C2 / reputación</th><th>Citas</th>'
                 '<th>Grupos</th><th>Canales</th><th>1.ª vez</th><th>Última</th><th>Msg</th></tr>' + "".join(trs) + '</table></div>')
    else:
        table = ('<div class="notice">Sin IOCs con esos filtros. Escanea los canales con el botón de arriba y aparecerán aquí '
                 '(IPs, dominios, URLs, hashes, emails y CVE).</div>')
    extra = dict(carry); extra.update(_ioc_qs(ioc))
    def pl(p):
        d = dict(extra)
        if p > 1: d["ioc_page"] = str(p)
        return html.escape(_tg_link("iocs", **d), quote=True)
    pag = ['<div class="pagination">']
    if page > 1: pag.append('<a href="' + pl(page - 1) + '">« Ant</a>')
    for p in range(max(1, page - 2), min(pages, page + 2) + 1):
        pag.append('<span class="cur">' + str(p) + '</span>' if p == page else '<a href="' + pl(p) + '">' + str(p) + '</a>')
    if page < pages: pag.append('<a href="' + pl(page + 1) + '">Sig »</a>')
    pag.append('</div>')
    return head + stats + charts_html + form + table + "".join(pag) + '<p class="muted">' + format(total, ",") + ' IOCs únicos · página ' + str(page) + ' de ' + str(pages) + '</p>'

_NAV_JS = r"""<script>
(function(){
  var links=[].slice.call(document.querySelectorAll('.tgnav a[href^="#"]'));
  if(!links.length||!('IntersectionObserver' in window))return;
  var map={}; links.forEach(function(a){map[a.getAttribute('href').slice(1)]=a;});
  var io=new IntersectionObserver(function(es){es.forEach(function(e){
    if(!e.isIntersecting)return;
    links.forEach(function(a){a.classList.remove('on');});
    var a=map[e.target.id]; if(a)a.classList.add('on');
  });},{rootMargin:'-15% 0px -75% 0px'});
  Object.keys(map).forEach(function(id){var sec=document.getElementById(id); if(sec)io.observe(sec);});
})();
</script>"""

def _legacy_redirect(path, qs):
    g = lambda k: (qs.get(k, [""])[0] or "").strip()
    if path == "/grupo":
        d = {"grupo": g("name") or g("q")}
        if g("live"): d["live"] = g("live")
        return "/telegram?" + urllib.parse.urlencode(d) + "#ficha"
    if path == "/mensajes":
        q = _feed_qs(feed_filters_from_qs(qs), int(g("page")) if g("page").isdigit() else None)
        return "/telegram" + (("?" + q) if q else "") + "#mensajes"
    if path == "/grupos": return "/telegram#grupos"
    return "/telegram#escaner"

def _tg_kpis():
    st = tg_stats(); f0 = feed_filters_from_qs({}); fs = tg_feed_stats(f0)
    ok = st["por_estado"].get("ok", 0)
    try: ng = len(_names_cached())
    except Exception: ng = 0
    ult = relative_time(st["hasta"]) if st.get("hasta") else "—"
    det = " · ".join(k_ + ": " + format(n_, ",") for k_, n_ in sorted(st["por_estado"].items(), key=lambda kv: -kv[1]))
    cards = [("📡", format(ok, ","), "Canales leídos (de " + format(st["canales"], ",") + " en total)", det), ("💬", format(st["mensajes"], ","), "Mensajes"),
             ("🔥", format(fs["hoy"], ","), "Mensajes hoy"), ("🧬", format(st["iocs"], ","), "IOCs"),
             ("👥", format(ng, ","), "Grupos conocidos"), ("🕒", html.escape(ult), "Último mensaje")]
    return '<div class="kpis">' + "".join('<div class="kpi"' + ((' title="' + html.escape(c_[3], quote=True) + '"') if len(c_) > 3 else "") + '><span class="ico">' + c_[0] + '</span><b>' + c_[1] + '</b><small>' + c_[2] + '</small></div>' for c_ in cards) + '</div>'

_UX_JS = r"""<script>
(function(){
  var b=document.createElement('button'); b.id='totop'; b.type='button'; b.title='Volver arriba'; b.textContent='↑';
  b.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'});}); document.body.appendChild(b);
  window.addEventListener('scroll',function(){b.classList.toggle('show',window.scrollY>600);},{passive:true});
  document.addEventListener('keydown',function(e){
    if(e.key!=='/'||e.ctrlKey||e.metaKey||e.altKey)return;
    var t=(e.target.tagName||'').toLowerCase(); if(t==='input'||t==='textarea'||t==='select')return;
    var q=document.querySelector('#mensajes input[name=q]'); if(q){e.preventDefault(); q.scrollIntoView({block:'center'}); q.focus();}
  });
})();
</script>"""

def web_telegram_panel(qs):
    """PANEL ÚNICO: escáner + ficha de grupo + gráficos + mensajes + grupos + canales."""
    g = lambda k: (qs.get(k, [""])[0] or "").strip()
    f = feed_filters_from_qs(qs)
    try: page = max(1, int(g("page") or 1))
    except ValueError: page = 1
    nav = ('<div class="tgnav"><a href="#escaner">🛰️ Escáner</a>' + ('<a href="#ficha">🕰️ Ficha</a>' if f["grupo"] else "") + '<a href="#graficos">📊 Gráficos</a>'
           '<a href="#mensajes">💬 Mensajes</a><a href="#iocs">🧬 IOCs y C2</a><a href="#grupos">👥 Grupos</a><a href="#canales">📡 Canales</a></div>')
    try: kpis = _tg_kpis()
    except Exception: kpis = ""
    parts = ['<h2>📡 Telegram · panel único</h2>', kpis, nav, '<section id="escaner">' + tg_scanner_card_html() + '</section>']
    if f["grupo"]: parts.append('<section id="ficha">' + _group_section(f["grupo"], g("live")) + '</section>')
    st = tg_feed_stats(f)
    parts.append('<section id="graficos">' + _charts_section(f, st) + '</section>')
    ioc = ioc_filters_from_qs(qs)
    try: ioc_page = max(1, int(g("ioc_page") or 1))
    except ValueError: ioc_page = 1
    ioc_carry = _ioc_qs(ioc)
    parts.append('<section id="mensajes">' + _feed_section(f, st, page, ioc_carry) + '</section>')
    parts.append('<section id="iocs">' + _iocs_section(f, ioc, ioc_page) + '</section>')
    parts.append('<section id="grupos">' + _groups_section() + '</section>')
    parts.append('<section id="canales">' + _channels_section() + '</section>')
    parts.append('<div class="notice">' + html.escape(DISCLAIMER) + '</div>')
    return web_page("Telegram", "".join(parts), extra_tail=_GROUPS_JS + _FEED_JS + _SCAN_JS + _IOC_JS + _NAV_JS + _UX_JS, mode=MODE_CYBER)

def api_feed(qs):
    f = feed_filters_from_qs(qs)
    try: limit = max(1, min(5000, int(qs.get("limit", ["200"])[0])))
    except ValueError: limit = 200
    try: offset = max(0, int(qs.get("offset", ["0"])[0]))
    except ValueError: offset = 0
    rows, total = tg_feed_query(f, limit, offset)
    lang, cache = _tr_export(rows, qs)
    evs = []
    for r in rows:
        d = tg_event_dict(r); tx = (r.get("text") or "")
        tr_ = cache.get(_tr_hash(tx)) if (lang and tx) else None
        if tr_ and tr_.strip() != tx.strip(): d["texto_traducido"] = tr_; d["idioma_destino"] = lang
        evs.append(d)
    data = {"total": total, "offset": offset, "limit": limit, "eventos": evs}
    return "application/json; charset=utf-8", json.dumps(data, ensure_ascii=False).encode("utf-8")

def csv_feed(qs):
    f = feed_filters_from_qs(qs)
    rows, _ = tg_feed_query(f, 20000, 0)
    lang, cache = _tr_export(rows, qs)
    buf = io.StringIO(); w = csv.writer(buf)
    w.writerow(["fecha", "canal", "grupos", "tipo", "salud", "energia", "views", "texto", "url"] + (["texto_traducido", "idioma_destino"] if lang else []))
    for r in rows:
        tx = (r.get("text") or "")
        extra = []
        if lang:
            tr_ = cache.get(_tr_hash(tx)) if tx else None
            extra = [(tr_.replace("\r", " ") if tr_ and tr_.strip() != tx.strip() else ""), lang if tr_ and tr_.strip() != tx.strip() else ""]
        _csv_row(w, [r.get("posted_at") or "", r["channel"], "; ".join(r["grupos"]), r["tipo"], int(bool(r["salud"])),
                    int(bool(r["energia"])), r.get("views") or "", tx.replace("\r", " "), r.get("url") or ""] + extra)
    return "text/csv; charset=utf-8", buf.getvalue().encode("utf-8-sig")

_SCAN_JS = """<script>
function scanOther(s){var o=s.parentNode.querySelector('.scan-other'); if(o){o.hidden=(s.value!=='otro'); if(!o.hidden)o.focus();}}
(function(){
 var card=document.getElementById('scan-card'); if(!card)return;
 var was=false, seen=0, busy=false, lastStart=null, LIVE=null, idx={}, cnt={}, total=0, LF='', LQ='';
 function fmt(s){if(s==null)return '—';var m=Math.floor(s/60),x=s%60;return m+':'+(x<10?'0':'')+x;}
 function set(id,t){var e=document.getElementById(id); if(e)e.textContent=t;}
 function upd(cb){
  if(busy){if(cb)setTimeout(cb,500); return;} busy=true;
  fetch('/api/escaner?desde='+seen,{cache:'no-store'}).then(function(r){return r.json();}).then(function(d){
   var j=d.job,b=d.base;
   if(lastStart!==null&&j.started!==lastStart){liveReset(); seen=0; lastStart=j.started; busy=false; setTimeout(upd,50); return;}
   lastStart=j.started;
   var res=d.results||[];
   if(res.length){liveAdd(res); seen=d.desde+res.length;}
   if(seen<d.total_results)setTimeout(upd,120);
   set('scan-base',b.canales+' canales · '+Number(b.mensajes).toLocaleString()+' mensajes · '+Number(b.iocs).toLocaleString()+' IOCs en la base');
   var run=document.getElementById('scan-run'),idle=document.getElementById('scan-idle');
   if(j.running){
    run.hidden=false; idle.hidden=true;
    var pct=j.total?Math.round(100*j.done/j.total):0;
    document.getElementById('scan-bar').style.width=pct+'%';
    set('scan-pct',pct+'%'); set('scan-note',j.note+(j.throttle?' · ⏳ '+j.throttle_note+' ('+j.throttle+' s)':''));
    var c=j.counts||{};
    set('scan-count',j.done+' / '+j.total+' canales · '+(c.ok||0)+' con mensajes · '+((c.sin_preview||0)+(c.vacio||0)+(c.inactivo||0))+' sin vista/vacíos/inactivos · '+(c.invitacion||0)+' invitaciones · '+(c.error||0)+' errores · +'+j.nuevos+' mensajes nuevos');
    var v=j.vias||{}; set('scan-via','Método: '+Object.keys(v).map(function(k){return k+' '+v[k];}).join(' · ')+(j.n429?' · límites de Telegram (429): '+j.n429+' · identidades cambiadas: '+j.rotaciones:''));
    set('scan-time','Tiempo '+fmt(j.elapsed)+' · quedan ≈ '+fmt(j.eta));
    var ul=document.getElementById('scan-log'); ul.innerHTML='';
    (j.log||[]).slice().reverse().forEach(function(l){var li=document.createElement('li'); li.textContent='@'+l.canal+' · '+l.status+(l.via?' · '+l.via:'')+(l.nuevos?' · +'+l.nuevos:'')+(l.err?' · '+l.err:''); ul.appendChild(li);});
   } else {
    run.hidden=true; idle.hidden=false;
    var msg=''; if(j.finished){var c2=j.counts||{}; msg='Último escaneo: '+j.note+' · '+j.done+' canales · '+(c2.ok||0)+' con mensajes · '+(c2.error||0)+' errores · +'+j.nuevos+' mensajes nuevos.'; if(j.error)msg+=' Error: '+j.error;}
    set('scan-last',msg);
    if(was){setTimeout(function(){location.reload();},1500);}
   }
   was=j.running;
  }).catch(function(){}).then(function(){busy=false; if(cb)cb();});
 }
 function liveReset(){LIVE=document.getElementById('scan-live'); if(LIVE)LIVE.innerHTML=''; idx={}; cnt={}; total=0; liveCounts();}
 function liveCounts(){
  var n=document.getElementById('live-n'); if(n)n.textContent='('+total.toLocaleString()+')';
  [].forEach.call(document.querySelectorAll('.live-filters button'),function(b){var k=b.dataset.f; b.textContent=b.dataset.l+' ('+(k?(cnt[k]||0):total).toLocaleString()+')';});
 }
 function liveFilter(){
  if(!LIVE)return;
  [].forEach.call(LIVE.children,function(li){li.hidden=!((!LF||li.dataset.s===LF)&&(!LQ||li.dataset.n.indexOf(LQ)>=0));});
 }
 function liveAdd(arr){
  LIVE=LIVE||document.getElementById('scan-live'); if(!LIVE)return;
  document.getElementById('scan-live-wrap').hidden=false;
  var frag=document.createDocumentFragment();
  arr.forEach(function(r){
   var li=idx[r.c];
   if(li){cnt[li.dataset.s]=(cnt[li.dataset.s]||1)-1; li.innerHTML='';}
   else{li=document.createElement('li'); idx[r.c]=li; li.dataset.n=r.c.toLowerCase(); total++; frag.insertBefore(li,frag.firstChild);}
   li.dataset.s=r.s; li.className='st-'+r.s; cnt[r.s]=(cnt[r.s]||0)+1;
   var a=document.createElement('b'); a.textContent='@'+r.c; li.appendChild(a);
   var m=document.createElement('span'); m.textContent=' · '+r.s+(r.v?' · '+r.v:'')+(r.n?' · +'+r.n:'')+(r.e?' · '+r.e:''); li.appendChild(m);
   if(r.s==='ok'){var l=document.createElement('a'); l.href='/telegram?grupo='+encodeURIComponent(r.c)+'#ficha'; l.textContent=' 📖'; l.title='Abrir su ficha'; li.appendChild(l);}
  });
  LIVE.insertBefore(frag,LIVE.firstChild); liveCounts(); liveFilter();
 }
 [].forEach.call(document.querySelectorAll('.live-filters button'),function(b){b.addEventListener('click',function(){
  LF=b.dataset.f; [].forEach.call(document.querySelectorAll('.live-filters button'),function(x){x.classList.toggle('on',x===b);}); liveFilter();});});
 var lq=document.getElementById('live-q'); if(lq)lq.addEventListener('input',function(){LQ=lq.value.toLowerCase(); liveFilter();});
 (function loop(){upd(function(){setTimeout(loop, document.hidden?15000:(was?2000:5000));});})();
})();
</script>"""

def _scan_select(name, label, options, default, title=""):
    """Desplegable con valores + 'Otro…' (cualquier número). Sin topes."""
    opts = []
    for o in options:
        v, t = (o if isinstance(o, tuple) else (o, o))
        opts.append('<option value="' + v + '"' + (" selected" if v == default else "") + '>' + html.escape(t) + '</option>')
    opts.append('<option value="otro">Otro…</option>')
    return ('<label class="muted" title="' + html.escape(title, quote=True) + '">' + html.escape(label) + ' '
            '<select name="' + name + '" onchange="scanOther(this)">' + "".join(opts) + '</select>'
            '<input name="' + name + '_otro" type="number" min="0" step="any" class="scan-other" hidden placeholder="nº" style="width:78px"></label>')

_LIST_INFO = {"v": None}
_IMPORT_DONE = [False]

def _list_info():
    if _LIST_INFO["v"] is None:
        fp = os.path.abspath(TG_CHANNELS_PATH)
        _LIST_INFO["v"] = {"path": fp, "file": os.path.exists(fp), "n_list": len(tg_load_channels()),
                           "n_dict": len([n for n in cracker_dict_verbatim() if _TG_USER_RX.match(n)])}
    return _LIST_INFO["v"]

def _ensure_imported():
    """Registra todos los nombres en la base la primera vez que se abre el panel (para ver los recuentos reales)."""
    if _IMPORT_DONE[0]: return
    _IMPORT_DONE[0] = True
    try: tg_import_channels()
    except Exception: _IMPORT_DONE[0] = False

def _scan_fields():
    return (_scan_select("paginas", "Páginas por canal", [("0", "Todas"), "1", "2", "3", "5", "10", "20", "50", "100", "200", "500", "1000"],
                         "0", "Todas = hasta el principio del canal") +
            _scan_select("hilos", "Hilos", [("0", "Todos (uno por canal)"), "1", "2", "4", "8", "16", "32", "64", "128", "256", "512"],
                         "0", "Todos = un hilo por canal; el programa regula solo cuántas peticiones van a la vez") +
            _scan_select("pausa", "Pausa (s)", [("0", "0 (sin pausa)"), "0.2", "0.5", "1", "2", "5", "10", "30", "60"],
                         "0", "Si Telegram pide frenar, se pausa solo"))

def _scan_group_form(name, profundo=False):
    d = {"tok": PANEL_TOKEN, "grupo": name, "paginas": "0", "hilos": "0", "pausa": "0", "modo": "profundo" if profundo else "incremental"}
    label = "🛰️ Escanear este grupo (profundo)" if profundo else "🛰️ Escanear este grupo ahora"
    return ('<form method="post" action="/escaner/grupo" class="clear-form">' + _hidden_inputs(d) +
            '<button class="scan-go" style="padding:.4rem .9rem;font-size:.8rem">' + label + '</button></form>')

def tg_name_directory():
    """Todos los nombres tal cual (lista de canales + diccionario + lo que haya en la base) con su estado."""
    lista = tg_load_channels(exact=True); dic = cracker_dict_verbatim()
    c = db_connect()
    try:
        rows = {}
        for r in c.execute("SELECT username, status, n_messages, group_name, origen, title, subscribers, last_error FROM tg_channels"):
            rows[r[0] if r[0].startswith("+") else r[0].lower()] = dict(r)
    finally:
        c.close()
    seen, out = {}, []
    def add(name, src):
        e = seen.get(name)
        if e is None:
            r = rows.get(name if name.startswith("+") else name.lower(), {})
            e = {"name": name, "orig": [], "status": r.get("status") or "—", "msgs": r.get("n_messages") or 0,
                 "group": r.get("group_name") or "", "title": r.get("title") or "", "subs": r.get("subscribers") or "",
                 "err": r.get("last_error") or ""}
            seen[name] = e; out.append(e)
        if src not in e["orig"]: e["orig"].append(src)
    for n in lista: add(n, "lista")
    for n in dic: add(n, "diccionario")
    known = {(n if n.startswith("+") else n.lower()) for n in seen}
    for k, r in rows.items():
        if k not in known: add(r["username"], r.get("origen") or "base")
    return out

_DL_CACHE = {"t": 0.0, "v": None}

def _all_names_for_datalist():
    if _DL_CACHE["v"] is None or time.time() - _DL_CACHE["t"] > 30:
        names, seen = [], set()
        for n in [e["name"] for e in tg_name_directory()] + [g["display"] for g in _names_cached()]:
            if n not in seen: seen.add(n); names.append(n)
        _DL_CACHE["v"] = names; _DL_CACHE["t"] = time.time()
    return _DL_CACHE["v"]

def tg_names_fragment():
    rows = tg_name_directory()
    cnt = Counter(r["status"] for r in rows)
    resumen = " · ".join(k + " " + str(v) for k, v in cnt.most_common())
    trs = []
    for r in rows:
        n = r["name"]
        search = " ".join([n, " ".join(r["orig"]), r["status"], r["group"], r["title"], r.get("err", "")]).lower()
        trs.append('<tr data-s="' + _ha(search) + '"><td><code>' + html.escape(n) + '</code></td><td>' + html.escape("+".join(r["orig"])) +
                   '</td><td>' + html.escape(r["status"]) + '</td><td class="muted">' + html.escape(r.get("err", "")[:60]) + '</td><td>' + format(r["msgs"], ",") + '</td><td>' + html.escape(r["group"]) +
                   '</td><td>' + html.escape(r["subs"]) + '</td><td><a href="' + _ha(_tg_link("ficha", grupo=n)) + '">📖</a> '
                   '<button type="button" class="chip" data-n="' + _ha(n) + '" onclick="pickGroup(this)" title="Ponerlo en el buscador de escaneo">🎯</button></td></tr>')
    return ('<p class="muted"><b>' + format(len(rows), ",") + '</b> nombres, todos tal cual (lista de canales + diccionario + base). Estados: ' +
            html.escape(resumen) + '. «error» = el último intento de leer ese canal falló (suele ser el límite de peticiones de Telegram, '
            'no el canal); lo ya leído se conserva. 📖 abre su ficha · 🎯 lo pone en el buscador para escanearlo.</p>'
            '<input id="nfilter" class="gfilterbox" placeholder="Filtrar nombres…" oninput="nfilter()" autocomplete="off">'
            '<div style="overflow:auto;max-height:520px"><table class="gtable" id="ntable"><tr><th>Nombre</th><th>Origen</th><th>Estado</th><th>Motivo (último intento)</th>'
            '<th>Msgs</th><th>Grupo</th><th>Subs</th><th></th></tr>' + "".join(trs) + '</table></div>')

def _dir_details():
    return ('<details class="gdet" id="dir-nombres" ontoggle="if(this.open)loadNombres()"><summary>📚 Directorio completo de nombres — '
            'todos tal cual (lista + diccionario + base)</summary><div id="dir-body" class="muted">Cargando…</div></details>')

def tg_scanner_card_html():
    _ensure_imported()
    st = tg_stats(); info = _list_info()
    tok = '<input type="hidden" name="tok" value="' + PANEL_TOKEN + '">'
    warn = ""
    if not info["file"]:
        warn = ('<div class="notice info">ℹ️ No tienes un <code>tg_channels.txt</code> propio (se buscaría en <code>' + html.escape(info["path"]) +
                '</code>). No pasa nada: se usa la lista incluida en el programa (' + str(info["n_list"]) + ' nombres). '
                'Si quieres añadir tus propios canales, crea el archivo ya relleno y edítalo: '
                '<form method="post" action="/canales/crear-lista" class="clear-form">' + tok +
                '<button class="clear-btn" style="border-color:rgba(103,232,249,.5);color:#a5f3fc">📄 Crear tg_channels.txt</button></form></div>')
    filtros = "".join('<button type="button" data-f="' + k + '" data-l="' + t_ + '"' + (' class="on"' if not k else "") + '>' + t_ + '</button>'
                      for k, t_ in (("", "Todos"), ("ok", "Con mensajes"), ("inactivo", "Inactivos"), ("sin_preview", "Sin vista"),
                                    ("vacio", "Vacíos"), ("invitacion", "Invitación"), ("error", "Error")))
    live = ('<div class="scan-live" id="scan-live-wrap" hidden><h4>📋 Canales verificados <span class="muted" id="live-n"></span></h4>'
            '<div class="live-filters">' + filtros + '<input id="live-q" placeholder="Filtrar por nombre…" autocomplete="off"></div>'
            '<ul id="scan-live" class="scan-live-list"></ul></div>')
    pl = tg_scan_plan(); nsk = sum(pl["skip"].values()); fm_ = lambda n: format(n, ",")
    nombres = {"sin_preview": "sin vista previa", "vacio": "vacíos", "inactivo": "inactivos", "invitacion": "invitaciones"}
    plan_html = ('<p class="muted" id="scan-plan">📋 <b>Todos los canales</b> escanea <b>' + fm_(pl["total"]) + '</b> · <b>Solo lo pendiente</b> escanea <b>' + fm_(pl["incremental"]) + '</b>' +
                 ((' (se saltan ' + fm_(nsk) + ' comprobados hace poco: ' + ", ".join(fm_(n_) + " " + nombres.get(k_, k_) for k_, n_ in pl["skip"].items()) + ')') if nsk else "") + '</p>')
    nerr = st["por_estado"].get("error", 0); errbox = ""
    if nerr:
        motivos = " · ".join(html.escape(m) + " ×" + format(n, ",") for m, n in tg_error_breakdown(3)) or "sin motivo guardado"
        errbox = ('<div class="notice info">ℹ️ <b>' + format(nerr, ",") + '</b> canales no se pudieron leer en su último intento (' + motivos + '). '
                  'Suele ser el límite de peticiones de Telegram o un canal que ya no existe: <b>no es un fallo de tu base</b> y lo ya leído se conserva. '
                  '<form method="post" action="/escaner/iniciar" class="scan-form" style="margin-top:.6rem">' + tok + _scan_fields() +
                  '<input type="hidden" name="modo" value="errores"><button class="scan-go">🔁 Reintentar solo los que dieron error</button></form></div>')
    listadd = ('<div class="scan-group"><h4>➕ Mi lista de canales <span class="muted">(' + str(info["n_list"]) + ' nombres)</span></h4>'
               '<p class="muted">Añade aquí más canales o grupos, <b>uno por línea</b> (vale @usuario, t.me/usuario o +invitación). Se guardan en '
               '<code>' + html.escape(os.path.basename(TG_CHANNELS_PATH)) + '</code> sin tocar el código, y quedan separados del diccionario y de los '
               'canales citados en mensajes: con <b>📋 Escanear solo mi lista</b> lees únicamente estos.</p>'
               '<form method="post" action="/lista/agregar" class="listadd-form">' + tok +
               '<textarea name="nombres" rows="3" placeholder="KillNet\n@NoName057_16\nt.me/CiberCanal" autocomplete="off"></textarea>'
               '<div class="listadd-btns"><button class="clear-btn" style="border-color:rgba(103,232,249,.5);color:#a5f3fc">➕ Añadir a mi lista</button>'
               '<button class="scan-go" name="escanear" value="1">➕ Añadir y escanear ahora</button></div></form></div>')
    gblock = ('<div class="scan-group"><h4>🎯 Buscar / escanear un grupo concreto</h4>'
              '<p class="muted">Escribe el nombre tal cual (o elige uno de la lista): <b>Ver ficha</b> abre su historia; <b>Escanear ahora</b> '
              'lanza un escaneo NUEVO de sus canales aunque ya lo hayas hecho antes, y busca también las variantes del nombre.</p>'
              '<div class="scan-gforms"><form method="get" action="/telegram#ficha" class="scan-form">'
              '<input name="grupo" list="grupos-dl" placeholder="KillNet, NoName057(16), +AbC…" autocomplete="off" style="min-width:230px">'
              '<button class="clear-btn" style="border-color:rgba(103,232,249,.5);color:#a5f3fc">📖 Ver ficha</button></form>'
              '<form method="post" action="/escaner/grupo" class="scan-form">' + tok +
              '<input id="gscan-name" name="grupo" list="grupos-dl" placeholder="Nombre del grupo o canal" autocomplete="off" '
              'style="min-width:230px" required>' + _scan_fields() +
              '<label class="muted"><input type="checkbox" name="modo" value="profundo" style="flex:none;min-width:0"> profundo</label>'
              '<button class="scan-go">🛰️ Escanear este grupo ahora</button></form></div></div>')
    return (
        '<div class="scan-card" id="scan-card">'
        '<h3 class="cyber" style="margin-top:0">🛰️ Escáner de Telegram <span class="muted" style="font-size:.7rem">programa v' + APP_VERSION + '</span></h3>' + warn + errbox +
        '<p class="muted">Lee de golpe <b>todos los nombres</b>: la lista de canales (' + str(info["n_list"]) + ') y los nombres del diccionario ('
        + str(info["n_dict"]) + ') con la lógica de Andrómeda (JSON → directo → RSS; las invitaciones + se abren y se lee lo público). '
        'Sin límites: todas las páginas y todos los hilos (el programa regula solo cuántas peticiones van a la vez y reintenta los errores). '
        'Se ejecuta en segundo plano.</p>'
        '<p class="muted" id="scan-base">' + str(st["canales"]) + ' canales · ' + format(st["mensajes"], ",") + ' mensajes · ' +
        format(st["iocs"], ",") + ' IOCs en la base</p>' + plan_html +
        '<div id="scan-idle"><form method="post" action="/escaner/iniciar" class="scan-form">' + tok + _scan_fields() +
        '<select name="modo"><option value="forzar" selected>Todos los canales (también inactivos, vacíos y sin vista previa)</option>'
        '<option value="incremental">Solo lo pendiente (salta los comprobados hace poco)</option>'
        '<option value="profundo">Profundo (vuelve a recorrer todo el historial)</option>'
        '<option value="errores">Reintentar solo los que dieron error</option></select>'
        '<label class="muted"><input type="checkbox" name="descubiertos" value="1" style="flex:none;min-width:0"> '
        'incluir todos los canales citados en mensajes</label>'
        '<button class="scan-go">▶ Escanear todos los canales</button>'
        '<button class="scan-go alt" name="solo" value="lista" title="Solo tu lista (' + str(info["n_list"]) + ' nombres + sus variantes). Sin diccionario ni canales citados en mensajes.">'
        '📋 Escanear solo mi lista</button></form>'
        '<p class="muted" id="scan-last"></p>' + _clear_form(
            "tg_escaner", "🗑 Limpiar escáner",
            "¿Limpiar el ESCÁNER?\n\nSe borra el historial de escaneos y el estado de cada canal (último escaneo y progreso).\n"
            "NO se borran mensajes, IOCs, canales ni grupos.\nEl próximo escaneo leerá todos los canales desde el principio.") + '</div>'
        '<div id="scan-run" hidden>'
        '<div class="pbar"><i id="scan-bar" style="width:0%"></i><span id="scan-pct">0%</span></div>'
        '<p id="scan-note" class="muted"></p><p id="scan-count"></p><p id="scan-via" class="muted"></p><p id="scan-time" class="muted"></p>'
        '<ul id="scan-log" class="scan-log"></ul>'
        '<form method="post" action="/escaner/parar">' + tok + '<button class="scan-stop">⏹ Parar</button></form></div>' + live + listadd + gblock + '</div>')

def api_scanner(qs=None):
    try: desde = max(0, int((qs or {}).get("desde", ["0"])[0]))
    except (ValueError, TypeError): desde = 0
    res, total = tg_job_results(desde)
    data = {"job": tg_job_state(), "base": _base_stats_cached(), "results": res, "desde": desde, "total_results": total}
    return "application/json; charset=utf-8", json.dumps(data, ensure_ascii=False).encode("utf-8")

# ===== v1.21: utilidades del buscador (indicadores, pivotes, informe, seguimiento, lotes) =====
_TLD_OK = {"com", "net", "org", "info", "biz", "xyz", "top", "site", "online", "club", "shop", "app", "dev", "cloud", "tech", "live", "store",
           "link", "click", "icu", "vip", "pro", "io", "ai", "co", "cc", "tv", "me", "to", "ws", "su", "onion", "gov", "edu", "mil", "int", "tk", "ml", "ga", "cf", "gq", "pw"}
_IP4_RX = re.compile(r"^(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)$")
_DOM_RX = re.compile(r"^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+([a-z]{2,24})$", re.I)
_IOC_NAMES = {"ip": "Dirección IP", "domain": "Dominio", "url": "URL", "md5": "Hash MD5", "sha1": "Hash SHA-1", "sha256": "Hash SHA-256", "cve": "CVE", "email": "Correo"}

def _refang_py(s):
    s = re.sub(r"hxxp", "http", s, flags=re.I)
    s = re.sub(r"\[\.\]|\(\.\)|\{\.\}|\[dot\]|\(dot\)", ".", s, flags=re.I)
    s = s.replace("[:]", ":").replace("[/]", "/")
    return re.sub(r"\[@\]|\(at\)|\[at\]", "@", s, flags=re.I)

def _defang_py(s):
    return re.sub(r"http", lambda m: "hxxp" if m.group(0)[0] == "h" else "Hxxp", s, flags=re.I).replace(".", "[.]").replace("@", "[@]")

def classify_ioc(q):
    """('ip'|'domain'|'url'|'md5'|'sha1'|'sha256'|'cve'|'email', valor_normalizado) si la búsqueda es un indicador; si no, None."""
    v = _refang_py((q or "").strip().strip("<>\"' "))
    if not v or " " in v or len(v) > 400: return None
    if re.match(r"^CVE-\d{4}-\d{4,7}$", v, re.I): return "cve", v.upper()
    for kind, n in (("sha256", 64), ("sha1", 40), ("md5", 32)):
        if re.match(r"^[a-fA-F0-9]{%d}$" % n, v): return kind, v.lower()
    if _IP4_RX.match(v): return "ip", v
    if re.match(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$", v): return "email", v.lower()
    if re.match(r"^https?://\S+$", v, re.I): return "url", v
    m = _DOM_RX.match(v)
    if m and (len(m.group(1)) == 2 or m.group(1).lower() in _TLD_OK): return "domain", v.lower()
    return None

def ioc_lookup(kind, value):
    """Qué sabe tu base local de Telegram de este indicador: citas, canales, grupos, fechas y mensajes de ejemplo."""
    c = db_connect()
    try:
        r = c.execute("SELECT COUNT(*), MIN(posted_at), MAX(posted_at), MAX(c2) FROM tg_iocs WHERE kind=? AND value=?", (kind, value)).fetchone()
        if not r or not r[0]: return None
        gc, cc = Counter(), Counter()
        for g_, ch in c.execute("SELECT groups, channel FROM tg_iocs WHERE kind=? AND value=? LIMIT 5000", (kind, value)):
            for x in (g_ or "").split("; "):
                if x.strip(): gc[x.strip()] += 1
            if ch: cc[ch] += 1
        samples = [dict(x) for x in c.execute("SELECT msg_url, channel, posted_at FROM tg_iocs WHERE kind=? AND value=? AND IFNULL(msg_url,'')!='' ORDER BY posted_at DESC LIMIT 5", (kind, value))]
        related = 0
        if kind == "domain":
            related = c.execute("SELECT COUNT(*) FROM (SELECT 1 FROM tg_iocs WHERE kind='url' AND value LIKE ? LIMIT 5001)", ("%" + value + "%",)).fetchone()[0]
        return {"n": r[0], "first": r[1], "last": r[2], "c2": bool(r[3]), "groups": gc.most_common(8), "channels": cc.most_common(8),
                "samples": samples, "related_urls": related}
    except sqlite3.Error:
        return None
    finally:
        c.close()

def _qe(s): return urllib.parse.quote(s, safe="")

def _links(items):
    return "".join('<a href="' + html.escape(u, quote=True) + '" target="_blank" rel="noopener noreferrer nofollow">' + html.escape(t_) + '</a>' for t_, u in items)

def pivot_html(q, mode, kind=None, value=None):
    """Enlaces de pivote (se abren en otra pestaña; esta herramienta no consulta nada de ellos)."""
    v = value or q; qq = '"' + v + '"'; E = _qe
    G = lambda s: ("Google", "https://www.google.com/search?q=" + E(s))
    groups = []
    if kind in ("ip", "domain", "url", "md5", "sha1", "sha256", "cve", "email"):
        if kind == "ip":
            groups.append(("Reputación y contexto", [("VirusTotal", "https://www.virustotal.com/gui/ip-address/" + E(v)), ("AbuseIPDB", "https://www.abuseipdb.com/check/" + E(v)),
                           ("Shodan", "https://www.shodan.io/host/" + E(v)), ("GreyNoise", "https://viz.greynoise.io/ip/" + E(v)), ("AlienVault OTX", "https://otx.alienvault.com/indicator/ip/" + E(v)),
                           ("urlscan", "https://urlscan.io/search/#" + E(v))]))
        elif kind == "domain":
            groups.append(("Reputación y contexto", [("VirusTotal", "https://www.virustotal.com/gui/domain/" + E(v)), ("urlscan", "https://urlscan.io/search/#" + E(v)),
                           ("AlienVault OTX", "https://otx.alienvault.com/indicator/domain/" + E(v)), ("crt.sh (certificados)", "https://crt.sh/?q=" + E(v)),
                           ("URLhaus", "https://urlhaus.abuse.ch/browse.php?search=" + E(v)), ("Whois", "https://who.is/whois/" + E(v))]))
        elif kind == "url":
            groups.append(("Reputación y contexto", [("VirusTotal", "https://www.virustotal.com/gui/search/" + E(v)), ("urlscan", "https://urlscan.io/search/#" + E(v)),
                           ("URLhaus", "https://urlhaus.abuse.ch/browse.php?search=" + E(v))]))
        elif kind in ("md5", "sha1", "sha256"):
            groups.append(("Reputación y contexto", [("VirusTotal", "https://www.virustotal.com/gui/file/" + E(v)), ("MalwareBazaar", "https://bazaar.abuse.ch/browse.php?search=" + E(v)),
                           ("Hybrid Analysis", "https://www.hybrid-analysis.com/search?query=" + E(v)), ("AlienVault OTX", "https://otx.alienvault.com/indicator/file/" + E(v))]))
        elif kind == "cve":
            groups.append(("Vulnerabilidad", [("NVD", "https://nvd.nist.gov/vuln/detail/" + E(v)), ("CVE.org", "https://www.cve.org/CVERecord?id=" + E(v)),
                           ("Exploit-DB", "https://www.exploit-db.com/search?cve=" + E(v[4:])), ("PoC en GitHub", "https://github.com/search?type=repositories&q=" + E(v)),
                           ("CISA KEV (vía Google)", "https://www.google.com/search?q=" + E('site:cisa.gov "known exploited" "' + v + '"'))]))
        elif kind == "email":
            groups.append(("Filtraciones", [("Have I Been Pwned", "https://haveibeenpwned.com/account/" + E(v))]))
        groups.append(("Dorks", [("Telegram", G('site:t.me ' + qq)[1]), ("Pastebin", G('site:pastebin.com ' + qq)[1]), ("GitHub", G('site:github.com ' + qq)[1]),
                       ("Malware / C2 / phishing", G(qq + ' (malware OR C2 OR phishing OR ransomware OR botnet)')[1]),
                       ("Informes", G(qq + ' (IOC OR "indicators of compromise" OR "threat report") filetype:pdf')[1])]))
        groups[-1] = ("Dorks", [(t_, u) for t_, u in groups[-1][1]])
    else:
        groups.append(("Buscadores y prensa", [G(qq), ("DuckDuckGo", "https://duckduckgo.com/?q=" + E(qq)), ("Bing", "https://www.bing.com/search?q=" + E(qq)),
                       ("Google Noticias", "https://news.google.com/search?q=" + E(qq)), ("GDELT", "https://api.gdeltproject.org/api/v2/doc/doc?mode=artlist&format=html&query=" + E(qq))]))
        groups.append(("Bases abiertas", [("Wikipedia ES", "https://es.wikipedia.org/w/index.php?search=" + E(v)), ("Wikipedia EN", "https://en.wikipedia.org/w/index.php?search=" + E(v)),
                       ("Wikidata", "https://www.wikidata.org/w/index.php?search=" + E(v)), ("OpenSanctions", "https://www.opensanctions.org/search/?q=" + E(v)),
                       ("ICIJ Offshore Leaks", "https://offshoreleaks.icij.org/search?q=" + E(v))]))
        if mode == MODE_CYBER:
            dk = [("Ransomware / filtraciones", G(qq + ' (ransomware OR breach OR leak OR "data dump")')[1]), ("Telegram", G('site:t.me ' + qq)[1]),
                  ("GitHub", G('site:github.com ' + qq)[1]), ("MITRE ATT&CK", G('site:attack.mitre.org ' + qq)[1]),
                  ("Malpedia", G('site:malpedia.caad.fkie.fraunhofer.de ' + qq)[1]), ("Informes (PDF)", G(qq + ' (APT OR "threat actor" OR TTPs) filetype:pdf')[1]),
                  ("Pastebin", G('site:pastebin.com ' + qq)[1])]
        else:
            dk = [("Detenciones / condenas ES", G(qq + ' (detenido OR arrestado OR capturado OR sentenciado OR "orden de captura")')[1]),
                  ("Arrests / indictments EN", G(qq + ' (arrested OR indicted OR sentenced OR extradited)')[1]),
                  ("Lavado / sanciones", G(qq + ' ("lavado de dinero" OR "money laundering" OR sanctions OR sanciones)')[1]),
                  ("Organismos oficiales", G(qq + ' (site:gov OR site:gob.mx OR site:europa.eu OR site:interpol.int)')[1]),
                  ("Telegram", G('site:t.me ' + qq)[1]), ("Documentos (PDF)", G(qq + ' filetype:pdf')[1])]
        groups.append(("Dorks (" + ("cyber" if mode == MODE_CYBER else "crimen") + ")", dk))
    loc = [("💬 Mensajes de Telegram", "/telegram?q=" + _qe(v) + "#mensajes"), ("🧬 IOCs", "/telegram?ioc_q=" + _qe(v) + "#iocs")]
    inner = '<div class="pv-group"><b>En tu base</b>' + "".join('<a href="' + html.escape(u, quote=True) + '">' + html.escape(t_) + '</a>' for t_, u in loc) + '</div>'
    inner += "".join('<div class="pv-group"><b>' + html.escape(t_) + '</b>' + _links(items) + '</div>' for t_, items in groups)
    return ('<details class="pivots"><summary>🔭 Pivotes OSINT para «' + html.escape(truncate(v, 60)) + '»</summary>'
            '<p class="muted">Enlaces externos para seguir investigando; se abren en otra pestaña. Esta herramienta no consulta nada de ellos.</p>' + inner + '</details>')

def _ioc_card(kind, value):
    lk = ioc_lookup(kind, value)
    cp = '<button type="button" class="cpbtn" data-cp="' + html.escape(value, quote=True) + '" title="Copia el valor real (sin defang)">Copiar</button>'
    h = '<div class="ioc-card"><h3>🧬 ' + _IOC_NAMES[kind] + ' reconocido · <code>' + html.escape(_defang_py(value)) + '</code> ' + cp + '</h3>'
    if not lk:
        return h + '<p class="muted">No aparece en tu base local de Telegram. Usa los pivotes de abajo para consultarlo fuera.</p></div>'
    fm = lambda x: (x or "")[:10] or "—"
    chips = "".join('<a class="pill" href="/telegram?grupo=' + _qe(g_) + '#ficha">' + html.escape(g_) + ' · ' + str(n) + '</a>' for g_, n in lk["groups"]) or '<span class="muted">sin grupo asociado</span>'
    chans = ", ".join('@' + html.escape(ch) + ' (' + str(n) + ')' for ch, n in lk["channels"])
    smp = " ".join('<a href="' + html.escape(s_["msg_url"], quote=True) + '" target="_blank" rel="noopener noreferrer nofollow">' + html.escape(fm(s_["posted_at"])) + ' · @' + html.escape(s_["channel"] or "") + '</a>' for s_ in lk["samples"])
    h += ('<p>Citado <b>' + format(lk["n"], ",") + '</b> veces · primera <b>' + fm(lk["first"]) + '</b> · última <b>' + fm(lk["last"]) + '</b>' +
          (' · <span class="c2flag">🔴 C2 candidato</span>' if lk["c2"] else '') + (' · aparece en <b>' + format(lk["related_urls"], ",") + '</b> URLs' if lk["related_urls"] else '') + '</p>')
    h += '<p><b>Grupos</b> ' + chips + '</p><p class="muted"><b>Canales</b> ' + chans + '</p>'
    if smp: h += '<p class="muted"><b>Mensajes</b> ' + smp + '</p>'
    h += '<p><a class="pill" href="/telegram?ioc_q=' + _qe(value) + '#iocs">Ver en el panel de IOCs →</a></p></div>'
    return h

_OP_RX = re.compile(r"(?i)(?:^|\s)(pais|país|country|tipo|type|senalado|señalado):(\S+)")
_OP_TYPES = {"persona": "person", "person": "person", "org": "org", "organizacion": "org", "organización": "org", "organization": "org", "desconocido": "unknown", "unknown": "unknown"}

def parse_operators(q):
    """`pais:MX tipo:org senalado:si` dentro de la búsqueda: se quitan del texto y quedan como filtros ya aplicados."""
    preset = {}
    def sub(m):
        k, v = m.group(1).lower(), m.group(2).strip('"\'')
        if k in ("pais", "país", "country"): preset["country"] = v
        elif k in ("tipo", "type"): preset["type"] = _OP_TYPES.get(v.lower(), v.lower())
        else: preset["sanc"] = v.lower() in ("si", "sí", "yes", "1", "true")
        return " "
    return " ".join(_OP_RX.sub(sub, " " + (q or "")).split()), preset

def md_briefing(eids, q="", mode=MODE_CRIME):
    """Informe en Markdown (resumen + fichas con fuentes) listo para pegar en un informe."""
    esc = lambda s: str(s or "").replace("|", "\\|").replace("\n", " ")
    ents = [x for x in (get_entity(int(i)) for i in list(eids)[:50]) if x]
    out = ["# Informe OSINT · " + mode + ((" · «" + q + "»") if q else ""), "",
           "_Generado " + datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC") + " con OsintCrime v" + APP_VERSION + "_", "", "> " + DISCLAIMER, "",
           "## Resumen", "", "| # | Nombre | Tipo | País | Fuentes | Evidencias | Señalamientos |", "|---|---|---|---|---|---|---|"]
    for i, r in enumerate(ents, 1):
        e = r["entity"]
        out.append("| %d | %s | %s | %s | %d | %d | %d |" % (i, esc(e["name"]), esc(e["type"]), esc(e.get("country")), len({x["source"] for x in r["evidence"]}), len(r["evidence"]), len(r["sanctions"])))
    out += ["", "## Fichas", ""]
    for r in ents:
        e = r["entity"]
        out += ["### " + e["name"], "", "- **Tipo:** " + str(e["type"]) + " · **Categoría:** " + str(e.get("category") or "") + ((" · **País:** " + e["country"]) if e.get("country") else "")]
        if e.get("description"): out.append("- **Descripción:** " + esc(e["description"])[:600])
        al = sorted({a["alias"] for a in r["aliases"] if a.get("alias") and a["alias"].lower() != e["name"].lower()})
        if al: out.append("- **Alias:** " + ", ".join(al[:25]))
        for sc in r["sanctions"]:
            out.append("- **Señalamiento:** " + " · ".join(x for x in (sc.get("list_name"), sc.get("program"), sc.get("listed_date")) if x))
        if r["evidence"]:
            out += ["", "**Fuentes (" + str(len(r["evidence"])) + "):**", ""]
            for ev in r["evidence"][:15]:
                t_ = esc(ev.get("title") or ev.get("url") or "")
                out.append("- " + (("[" + t_ + "](" + ev["url"] + ")") if ev.get("url") else t_) + " — _" + esc(ev.get("source")) + "_")
        out.append("")
    return "\n".join(out)

# ---- seguimiento (⭐) ----
_WATCH_TAGS = ("", "vigilar", "investigando", "confirmado", "descartado")
_WATCH_READY = {"ok": False}

def _watch_ensure(c):
    if _WATCH_READY["ok"]: return
    c.execute("CREATE TABLE IF NOT EXISTS watch (entity_id INTEGER PRIMARY KEY, note TEXT, tag TEXT, added_at TEXT)")
    c.commit(); _WATCH_READY["ok"] = True

def watch_ids():
    c = db_connect()
    try:
        _watch_ensure(c); return [r[0] for r in c.execute("SELECT entity_id FROM watch")]
    finally:
        c.close()

def watch_toggle(eid):
    try: eid = int(eid)
    except (TypeError, ValueError): return {"error": "id no válido"}
    c = db_connect()
    try:
        _watch_ensure(c)
        if not c.execute("SELECT 1 FROM entities WHERE id=?", (eid,)).fetchone(): return {"error": "entidad no encontrada"}
        if c.execute("SELECT 1 FROM watch WHERE entity_id=?", (eid,)).fetchone():
            c.execute("DELETE FROM watch WHERE entity_id=?", (eid,)); on = False
        else:
            c.execute("INSERT INTO watch(entity_id, note, tag, added_at) VALUES (?,?,?,?)", (eid, "", "vigilar", now_iso())); on = True
        c.commit(); return {"on": on}
    finally:
        c.close()

def watch_note(eid, note, tag):
    try: eid = int(eid)
    except (TypeError, ValueError): return {"error": "id no válido"}
    tag = tag if tag in _WATCH_TAGS else ""
    c = db_connect()
    try:
        _watch_ensure(c)
        if not c.execute("SELECT 1 FROM watch WHERE entity_id=?", (eid,)).fetchone(): return {"error": "no está en seguimiento"}
        c.execute("UPDATE watch SET note=?, tag=? WHERE entity_id=?", ((note or "")[:2000], tag, eid)); c.commit(); return {"ok": True}
    finally:
        c.close()

def watch_rows():
    c = db_connect()
    try:
        _watch_ensure(c)
        return [dict(r) for r in c.execute("""SELECT w.entity_id AS id, w.note, w.tag, w.added_at, e.name, e.type, e.category, e.country,
                 (SELECT COUNT(*) FROM evidence v WHERE v.entity_id=e.id) AS n_ev, (SELECT COUNT(*) FROM sanctions s WHERE s.entity_id=e.id) AS n_sanc
                 FROM watch w JOIN entities e ON e.id=w.entity_id ORDER BY w.added_at DESC""")]
    finally:
        c.close()

def csv_watch():
    buf = io.StringIO(); w = csv.writer(buf)
    w.writerow(["id", "nombre", "tipo", "categoria", "pais", "evidencias", "senalamientos", "etiqueta", "nota", "desde"])
    for r in watch_rows():
        _csv_row(w, [r["id"], r["name"], r["type"], r["category"], r["country"] or "", r["n_ev"], r["n_sanc"], r["tag"] or "", (r["note"] or "").replace("\r", " "), r["added_at"] or ""])
    return "text/csv; charset=utf-8", buf.getvalue().encode("utf-8-sig"), {"Content-Disposition": 'attachment; filename="seguimiento.csv"'}

_WATCH_JS = r"""<script>
(function(){
 function post(url,params){var b=new URLSearchParams(params); b.set('tok',(typeof _TOK!=='undefined'?_TOK:'')); return fetch(url,{method:'POST',body:b}).then(function(r){return r.json();});}
 [].forEach.call(document.querySelectorAll('#wtable tr[data-id]'),function(tr){
  var id=tr.dataset.id, sel=tr.querySelector('select'), ta=tr.querySelector('textarea'), st=tr.querySelector('.wsave');
  function save(){post('/seguir/nota',{eid:id,tag:sel.value,note:ta.value}).then(function(){st.textContent='✓ guardado'; setTimeout(function(){st.textContent='';},1500);});}
  sel.addEventListener('change',save); ta.addEventListener('blur',save);
 });
})();
</script>"""

def web_watch(mode=MODE_CRIME):
    rows = watch_rows()
    if not rows:
        body = ('<h2 class="toolsh">⭐ Seguimiento</h2><p class="muted">Todavía no sigues ninguna entidad. Pulsa <b>☆</b> en un resultado o en una ficha para añadirla aquí con '
                'una etiqueta y tus notas (se guardan en tu base local).</p>')
        return web_page("Seguimiento", body, mode=mode)
    trs = []
    for r in rows:
        opts = "".join('<option value="' + t_ + '"' + (" selected" if (r["tag"] or "") == t_ else "") + '>' + (t_ or "(sin etiqueta)") + '</option>' for t_ in _WATCH_TAGS)
        trs.append('<tr data-id="' + str(r["id"]) + '"><td><button type="button" class="wstar on" data-id="' + str(r["id"]) + '" title="Quitar de seguimiento">★</button></td>'
                   '<td><a class="notr" href="/e/' + str(r["id"]) + '">' + html.escape(r["name"]) + '</a><br><span class="muted">' + html.escape(r["type"] or "") + ' · ' + html.escape(r["category"] or "") +
                   ((' · ' + html.escape(r["country"])) if r["country"] else '') + '</span></td>'
                   '<td>' + str(r["n_ev"]) + ' ev · ' + str(r["n_sanc"]) + ' señ.</td><td><select>' + opts + '</select></td>'
                   '<td><textarea rows="2" placeholder="Notas…">' + html.escape(r["note"] or "") + '</textarea><span class="wsave muted"></span></td>'
                   '<td class="muted">' + html.escape((r["added_at"] or "")[:10]) + '</td>'
                   '<td><a class="pill" href="/buscar?q=' + _qe(r["name"]) + '&mode=' + html.escape(r["category"] or "crime") + '&refrescar=1">↻ Actualizar</a></td></tr>')
    body = ('<h2 class="toolsh">⭐ Seguimiento <span class="muted" style="font-size:.9rem">(' + str(len(rows)) + ')</span></h2>'
            '<p class="muted">Tus entidades en vigilancia. Cambia la etiqueta o escribe una nota y se guarda sola. <a class="pill" href="/seguimiento.csv">⬇ CSV</a></p>'
            '<table class="gtable" id="wtable"><tr><th></th><th>Entidad</th><th>Datos</th><th>Etiqueta</th><th>Notas</th><th>Desde</th><th></th></tr>' + "".join(trs) + '</table>')
    return web_page("Seguimiento", body, extra_tail=_WATCH_JS, mode=mode)

# ---- búsqueda por lotes ----
def api_buscar(q, mode):
    q = " ".join((q or "").split())[:120]
    if not q: return {"error": "vacío"}
    ioc = classify_ioc(q)
    if ioc:
        lk = ioc_lookup(*ioc)
        return {"q": q, "ioc": ioc[0], "n": (lk["n"] if lk else 0), "sanc": 0, "top": [], "groups": ([g_ for g_, _ in lk["groups"][:3]] if lk else []), "dt": 0}
    t0, errors = time.time(), []
    try: rows, _m = smart_search(q, per_source=20, category=mode, errors=errors)
    except Exception as e: return {"q": q, "error": str(e)[:120]}
    top = [{"id": r["id"], "name": r["name"], "type": r["type"], "country": r.get("country") or "", "src": r["n_sources"], "ev": r["n_evidence"], "sanc": r.get("n_sanctions") or 0, "score": r.get("score", 100)} for r in rows[:5]]
    return {"q": q, "n": len(rows), "sanc": sum(1 for r in rows if (r.get("n_sanctions") or 0) > 0), "top": top, "dt": round(time.time() - t0, 1), "err": len(errors)}

_BATCH_HTML = r"""
<h2 class="toolsh">🗂️ Búsqueda por lotes</h2>
<p class="muted">Pega hasta 40 nombres (uno por línea). Se buscan de uno en uno y ves el resumen según avanza. Si pegas IPs, dominios, hashes o CVEs, esos se miran en tu base local de Telegram.</p>
<textarea id="b-in" rows="8" placeholder="Cartel de Sinaloa&#10;Los Zetas&#10;LockBit&#10;185.220.101.5" spellcheck="false"></textarea>
<div class="tool-row"><select id="b-mode"><option value="crime">Crimen</option><option value="cyber">Cyber</option></select>
 <button type="button" class="btn-red" id="b-go">Buscar todos</button><button type="button" id="b-stop" hidden>Parar</button>
 <span id="b-prog" class="muted"></span><button type="button" id="b-csv" hidden>⬇ CSV</button></div>
<table class="gtable" id="b-tab"><tr><th>#</th><th>Consulta</th><th>Entidades</th><th>Señaladas</th><th>Mejor coincidencia</th><th>Tiempo</th></tr></table>
"""
_BATCH_JS = r"""<script>
(function(){
 function $(id){return document.getElementById(id);}
 if(document.querySelector('.mode-switch .active-cyber'))$('b-mode').value='cyber';
 var stop=false, out=[];
 function cell(tr,txt,href){var td=document.createElement('td'); if(href){var a=document.createElement('a'); a.href=href; a.textContent=txt; td.appendChild(a);} else td.textContent=txt; tr.appendChild(td); return td;}
 async function one(q,i,mode){
  var tr=document.createElement('tr'); cell(tr,String(i+1)); cell(tr,q,'/buscar?q='+encodeURIComponent(q)+'&mode='+mode); var tdn=cell(tr,'…'); var tds=cell(tr,''); var tdt=cell(tr,''); var tdd=cell(tr,''); $('b-tab').appendChild(tr);
  var row={consulta:q,entidades:'',senaladas:'',mejor:'',url:'',tiempo:''};
  try{
   var d=await (await fetch('/api/buscar?q='+encodeURIComponent(q)+'&mode='+mode)).json();
   if(d.error){tdn.textContent='error'; row.entidades='error: '+d.error;}
   else if(d.ioc){tdn.textContent='IOC '+d.ioc+' · '+d.n+' citas'; tdt.textContent=(d.groups||[]).join(', '); row.entidades='IOC '+d.ioc+' · '+d.n+' citas'; row.mejor=(d.groups||[]).join(', ');}
   else{ tdn.textContent=d.n; tds.textContent=d.sanc; tdd.textContent=d.dt+' s'; row.entidades=d.n; row.senaladas=d.sanc; row.tiempo=d.dt;
    if(d.top&&d.top[0]){var t=d.top[0]; tdt.textContent=''; var a=document.createElement('a'); a.href='/e/'+t.id; a.textContent=t.name+' ('+t.type+(t.country?' · '+t.country:'')+')'; tdt.appendChild(a); row.mejor=t.name; row.url=location.origin+'/e/'+t.id;} }
  }catch(e){tdn.textContent='error'; row.entidades='error';}
  out.push(row);
 }
 $('b-go').addEventListener('click',async function(){
  var lines=$('b-in').value.split('\n').map(function(s){return s.trim();}).filter(Boolean).slice(0,40), mode=$('b-mode').value;
  if(!lines.length)return; stop=false; out=[]; var t=$('b-tab'); while(t.rows.length>1)t.deleteRow(1);
  $('b-go').hidden=true; $('b-stop').hidden=false; $('b-csv').hidden=true;
  for(var i=0;i<lines.length&&!stop;i++){ $('b-prog').textContent='Buscando '+(i+1)+' de '+lines.length+'…'; await one(lines[i],i,mode); }
  $('b-prog').textContent=stop?'Detenido.':'Listo: '+lines.length+' consultas.'; $('b-go').hidden=false; $('b-stop').hidden=true; $('b-csv').hidden=!out.length;
 });
 $('b-stop').addEventListener('click',function(){stop=true;});
 $('b-csv').addEventListener('click',function(){
  var k=['consulta','entidades','senaladas','mejor','url','tiempo'];
  var csv=[k.join(',')].concat(out.map(function(o){return k.map(function(x){return '"'+String(o[x]).replace(/"/g,'""')+'"';}).join(',');})).join('\n');
  var a=document.createElement('a'); a.href=URL.createObjectURL(new Blob([csv],{type:'text/csv'})); a.download='lote.csv'; document.body.appendChild(a); a.click(); a.remove();
 });
})();
</script>"""

def web_batch(mode=MODE_CRIME):
    return web_page("Búsqueda por lotes", _BATCH_HTML, extra_tail=_BATCH_JS, mode=mode)

# ===== v1.22: motor de relevancia (más cobertura y filtrado exacto de lo que pides) =====
_TR_CYR = {"а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "e", "ж": "zh", "з": "z", "и": "i", "й": "y", "к": "k", "л": "l", "м": "m", "н": "n",
           "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u", "ф": "f", "х": "kh", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "shch", "ъ": "", "ы": "y",
           "ь": "", "э": "e", "ю": "yu", "я": "ya", "і": "i", "ї": "yi", "є": "ye", "ґ": "g"}
_TR_GRE = {"α": "a", "β": "v", "γ": "g", "δ": "d", "ε": "e", "ζ": "z", "η": "i", "θ": "th", "ι": "i", "κ": "k", "λ": "l", "μ": "m", "ν": "n", "ξ": "x", "ο": "o",
           "ά": "a", "έ": "e", "ή": "i", "ί": "i", "ό": "o", "ύ": "y", "ώ": "o", "ϊ": "i", "ϋ": "y", "ΐ": "i", "ΰ": "y",
           "π": "p", "ρ": "r", "σ": "s", "ς": "s", "τ": "t", "υ": "y", "φ": "f", "χ": "ch", "ψ": "ps", "ω": "o"}
_TR_ARA = {"ا": "a", "أ": "a", "إ": "i", "آ": "a", "ب": "b", "ت": "t", "ث": "th", "ج": "j", "ح": "h", "خ": "kh", "د": "d", "ذ": "dh", "ر": "r", "ز": "z", "س": "s",
           "ش": "sh", "ص": "s", "ض": "d", "ط": "t", "ظ": "z", "ع": "a", "غ": "gh", "ف": "f", "ق": "q", "ك": "k", "ل": "l", "م": "m", "ن": "n", "ه": "h", "و": "w",
           "ي": "y", "ى": "a", "ة": "a", "ء": "", "ئ": "y", "ؤ": "w"}
_TR_ALL = {}
for _m in (_TR_CYR, _TR_GRE, _TR_ARA): _TR_ALL.update(_m)
_LEET = str.maketrans({"0": "o", "1": "i", "3": "e", "4": "a", "5": "s", "7": "t", "@": "a", "$": "s"})

def translit(s):
    """Cirílico, griego y árabe → alfabeto latino (aproximado); el resto queda igual."""
    return "".join(_TR_ALL.get(ch, ch) for ch in (s or "").lower())

def fold(s):
    """Texto comparable: sin mayúsculas, sin acentos, transliterado y sin signos."""
    s = strip_accents(translit(s))
    s = re.sub(r"[^\w\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def deleet(s):
    """n0name → noname, l0ckb1t → lockbit (solo dígitos ENTRE letras; NoName057, APT28 o 4chan se quedan igual)."""
    return re.sub(r"(?<=[A-Za-z])[0-9@$](?=[A-Za-z])", lambda m: m.group(0).translate(_LEET), s or "")

def jaro_winkler(a, b):
    if a == b: return 1.0
    la, lb = len(a), len(b)
    if not la or not lb: return 0.0
    rng = max(la, lb) // 2 - 1
    ma, mb = [False] * la, [False] * lb; m = 0
    for i in range(la):
        for j in range(max(0, i - rng), min(lb, i + rng + 1)):
            if not mb[j] and a[i] == b[j]: ma[i] = mb[j] = True; m += 1; break
    if not m: return 0.0
    k = t = 0
    for i in range(la):
        if ma[i]:
            while not mb[k]: k += 1
            if a[i] != b[k]: t += 1
            k += 1
    jaro = (m / la + m / lb + (m - t / 2) / m) / 3
    p = 0
    for x, y in zip(a[:4], b[:4]):
        if x != y: break
        p += 1
    return jaro + p * 0.1 * (1 - jaro)

def lev(a, b, mx=3):
    """Distancia de edición (con transposiciones); devuelve mx+1 si supera mx."""
    if a == b: return 0
    if abs(len(a) - len(b)) > mx: return mx + 1
    prev2, prev = None, list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        cur = [i] + [0] * len(b); best = cur[0]
        for j in range(1, len(b) + 1):
            c = 0 if a[i - 1] == b[j - 1] else 1
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + c)
            if prev2 is not None and i > 1 and j > 1 and a[i - 1] == b[j - 2] and a[i - 2] == b[j - 1]: cur[j] = min(cur[j], prev2[j - 2] + 1)
            best = min(best, cur[j])
        if best > mx: return mx + 1
        prev2, prev = prev, cur
    return prev[-1]

def trigrams(s):
    s = " " + s + " "
    return {s[i:i + 3] for i in range(len(s) - 2)}

def phon(s):
    """Clave fonética sencilla (español/inglés): lokbit y lockbit dan la misma."""
    t = fold(s).replace(" ", "")
    for a, b in (("ph", "f"), ("ck", "k"), ("qu", "k"), ("ch", "x"), ("sh", "x"), ("ll", "y"), ("kh", "k")): t = t.replace(a, b)
    t = re.sub(r"c(?=[ei])", "s", t).replace("c", "k").replace("q", "k").replace("z", "s").replace("v", "b").replace("h", "")
    t = re.sub(r"(.)\1+", r"\1", t)
    return t[:1] + re.sub(r"[aeiouy]", "", t[1:])

def _fuzzy_window(q, t):
    """¿Aparece en t (ya plegado) algo casi igual a q? (erratas de 1-2 letras, palabras pegadas o separadas)."""
    qt = q.split(); tt = t.split(); k = len(qt); qn = "".join(qt)
    if len(qn) < 5 or not tt: return False
    q3 = {qn[i:i + 3] for i in range(len(qn) - 2)}; tn = "".join(tt)
    if sum(1 for g in q3 if g in tn) < max(2, int(len(q3) * 0.4)): return False        # filtro rápido
    mx = 1 if len(qn) < 10 else 2
    for size in {k, k + 1, max(1, k - 1)}:
        for i in range(0, len(tt) - size + 1):
            w = "".join(tt[i:i + size])
            if abs(len(w) - len(qn)) > mx or w[:1] != qn[:1]: continue
            if lev(qn, w, mx) <= mx: return True
    return False

def _bounded_in(ql, nf):
    """ql aparece dentro del nombre empezando y acabando en límites de palabra (lockbit NO está en «block bit»)."""
    toks = nf.split(); nl = "".join(toks); starts, ends, pos = set(), set(), 0
    for t in toks: starts.add(pos); pos += len(t); ends.add(pos)
    i = nl.find(ql)
    while i != -1:
        if i in starts and i + len(ql) in ends: return True
        i = nl.find(ql, i + 1)
    return False

def _tok_cover(qf, nf):
    """Fracción de palabras de la consulta (4+ letras) que aparecen en el nombre tal cual, con errata de 1 letra o sonando igual."""
    qts = [t for t in qf.split() if len(t) >= 4]; nts = nf.split()
    if not qts: return 0.0, 0
    hit = fuzzy = 0
    for qt in qts:
        if qt in nts: hit += 1; continue
        for nt in nts:
            if len(nt) >= 4 and ((qt[0] == nt[0] and lev(qt, nt, 1) <= 1 and len(qt) >= 6) or (len(qt) >= 6 and phon(qt) == phon(nt))):
                hit += 1; fuzzy += 1; break
    return hit / len(qts), fuzzy

def relevance_one(qf, nf, is_alias=False, _plain=False):
    """Parecido entre la consulta plegada y un nombre plegado → (puntos 0-100, motivo)."""
    if not qf or not nf: return 0, ""
    off = -4 if is_alias else 0
    ql, nl = qf.replace(" ", ""), nf.replace(" ", "")
    if qf == nf: return 100 + off, ("alias exacto" if is_alias else "nombre exacto")
    if ql == nl: return 97 + off, "mismo nombre (sin espacios)"
    if not _plain:
        qd = fold(deleet(qf))
        if qd != qf:
            sc, w = relevance_one(qd, nf, is_alias, True)
            if sc: return max(0, sc - 6), w + " (ofuscado con números)"
    qt, nt = set(qf.split()), set(nf.split())
    if qt and qt <= nt: return int(80 + 14 * len(qt) / len(nt)) + off, "contiene todas las palabras"
    if len(nl) >= 5 and nt and nt <= qt: return 70 + off, "su nombre está dentro de tu búsqueda"
    if len(ql) >= 4 and _bounded_in(ql, nf): return 74 + off, "contiene el texto"
    cov, fz = _tok_cover(qf, nf)                                       # palabra por palabra (errata / transliteración)
    if cov >= 1.0 and fz: return 82 + off, "casi igual (errata o transliteración)"
    if len(ql) >= 6:                                                   # erratas: solo con nombres de 6+ letras
        mx = 2 if len(ql) >= 10 else 1
        d = lev(ql, nl, mx)
        if d <= mx and ql[:2] == nl[:2]: return 88 - 6 * d + off, "casi igual (errata)"
    if len(ql) >= 7 and ql[:1] == nl[:1] and abs(len(ql) - len(nl)) <= 2:
        jw = jaro_winkler(ql, nl)
        if jw >= 0.92: return int(jw * 86) + off, "muy parecido"
    if len(ql) >= 6 and ql[:1] == nl[:1] and phon(ql) == phon(nl): return 72 + off, "suena parecido"
    if len(ql) >= 6 and ql[:1] == nl[:1]:
        ta, tb = trigrams(ql), trigrams(nl)
        j = len(ta & tb) / max(1, len(ta | tb))
        if j >= 0.55: return int(35 + j * 50) + off, "parecido"
    return 0, ""

def relevance(alt_text, ent):
    """ent: {name, aliases[], description, snips[]} → (puntos 0-100, motivo corto en español)."""
    qf = fold(alt_text); best, why = 0, ""
    cands = [(ent.get("name") or "", False)] + [(a, True) for a in (ent.get("aliases") or [])]
    for nm, al in cands:
        sc, w = relevance_one(qf, fold(nm), al)
        if sc > best: best, why = sc, w + ((" · «" + truncate(nm, 40) + "»") if al and w else "")
    if best < 60 and qf:
        hay = fold(" ".join([ent.get("description") or ""] + list(ent.get("snips") or [])))
        qt = [t for t in qf.split() if len(t) > 2]
        has = lambda t: re.search(r"(?<!\w)" + re.escape(t) + r"(?!\w)", hay) is not None
        sc, w = 0, ""
        if len(qf) > 2 and has(qf): sc, w = 62, "mencionado en su descripción o fuentes"
        elif qt and all(has(t) for t in qt): sc, w = 50, "todas las palabras salen en su descripción o fuentes"
        elif qt:
            hit = sum(1 for t in qt if has(t))
            if hit: sc, w = int(30 * hit / len(qt)), "solo algunas palabras salen en la descripción"
        if sc > best: best, why = sc, w
    return best, why

_QTOK = re.compile(r'(-?)"([^"]+)"|(\S+)')

def parse_query(q):
    """"frase exacta", +obligatorio, -excluir y A OR B → alternativas de búsqueda + filtros duros."""
    q = " ".join((q or "").split())
    alts, cur, must, phr, exc = [], [], [], [], []
    for m in _QTOK.finditer(q):
        neg, quoted, word = m.group(1), m.group(2), m.group(3)
        if quoted is not None:
            f = fold(quoted)
            if not f: continue
            if neg: exc.append(f)
            else: phr.append(f); cur.append(quoted)
        elif word == "OR":
            if cur: alts.append(" ".join(cur)); cur = []
        elif word.startswith("-") and len(word) > 1 and re.match(r"[^\W\d_]", word[1:]) and fold(word[1:]): exc.append(fold(word[1:]))
        elif word.startswith("+") and len(word) > 1 and re.match(r"[^\W\d_]", word[1:]) and fold(word[1:]): must.append(fold(word[1:])); cur.append(word[1:])
        else: cur.append(word)
    if cur: alts.append(" ".join(cur))
    return {"raw": q, "alts": [a for a in alts if a.strip()][:4], "must": must, "phrases": phr, "exclude": exc}

def _passes_hard(spec, ent):
    """(True, '') si cumple +/«»/- ; si no, (False, 'must'|'exc')."""
    if not (spec["must"] or spec["phrases"] or spec["exclude"]): return True, ""
    hay = fold(" ".join([ent.get("name") or "", " ".join(ent.get("aliases") or []), ent.get("description") or "", " ".join(ent.get("snips") or [])]))
    word = lambda t: re.search(r"(?<!\w)" + re.escape(t) + r"(?!\w)", hay) is not None
    for x in spec["exclude"]:
        if word(x) or (" " in x and x in hay): return False, "exc"
    for ph in spec["phrases"]:
        if ph not in hay: return False, "must"
    for t in spec["must"]:
        if not word(t): return False, "must"
    return True, ""

def _haystacks(ids):
    out = {i: {"aliases": [], "snips": []} for i in ids}
    if not ids: return out
    ids = list(ids); c = db_connect()
    try:
        for k in range(0, len(ids), 400):
            part = ids[k:k + 400]; qm = ",".join("?" * len(part))
            for r in c.execute("SELECT entity_id, alias FROM aliases WHERE entity_id IN (%s)" % qm, part):
                if r[0] in out: out[r[0]]["aliases"].append(r[1])
            for r in c.execute("SELECT entity_id, title, snippet FROM evidence WHERE entity_id IN (%s)" % qm, part):
                d = out.get(r[0])
                if d is not None and len(d["snips"]) < 12: d["snips"].append(" ".join(x for x in (r[1], r[2]) if x))
    finally:
        c.close()
    return out

_LOCAL_IDX = {"stamp": None, "mode": None, "items": [], "inv": {}}

def _local_index(mode):
    stamp = _db_stamp()
    if _LOCAL_IDX["stamp"] == stamp and _LOCAL_IDX["mode"] == mode: return _LOCAL_IDX
    c = db_connect()
    try:
        ents = {r[0]: {"id": r[0], "name": r[1], "description": r[2] or "", "aliases": []} for r in c.execute("SELECT id, name, description FROM entities WHERE category=?", (mode,))}
        for r in c.execute("SELECT a.entity_id, a.alias FROM aliases a JOIN entities e ON e.id=a.entity_id WHERE e.category=?", (mode,)):
            if r[0] in ents and r[1]: ents[r[0]]["aliases"].append(r[1])
    finally:
        c.close()
    items = list(ents.values()); inv = {}
    for idx, it in enumerate(items):
        for f in [fold(it["name"])] + [fold(a) for a in it["aliases"]]:
            for g in trigrams(f.replace(" ", "")): inv.setdefault(g, set()).add(idx)
    _LOCAL_IDX.update({"stamp": stamp, "mode": mode, "items": items, "inv": inv})
    return _LOCAL_IDX

def local_fuzzy(alt, mode, exclude=(), min_score=55, limit=12):
    """Entidades que YA tienes guardadas y se parecen a la búsqueda (aunque las fuentes no las devolvieran esta vez)."""
    idx = _local_index(mode); qn = fold(alt).replace(" ", "")
    if len(qn) < 3: return []
    tg = trigrams(qn); cnt = Counter()
    for g in tg:
        for i in idx["inv"].get(g, ()): cnt[i] += 1
    need = max(2, int(len(tg) * 0.3)); res = []
    for i, n in cnt.most_common(400):
        if n < need: break
        it = idx["items"][i]
        if it["id"] in exclude: continue
        sc, why = relevance(alt, {"name": it["name"], "aliases": it["aliases"], "description": it["description"], "snips": []})
        if sc >= min_score: res.append((sc, why, it))
    res.sort(key=lambda x: -x[0])
    return res[:limit]

def did_you_mean(q, mode, limit=5):
    """Nombres conocidos (tu base, diccionario, grupos) muy parecidos a lo escrito: ¿quisiste decir…?"""
    qf = fold(q).replace(" ", "")
    if len(qf) < 4: return []
    pool = [it["name"] for it in _local_index(mode)["items"]]
    if mode == MODE_CYBER:
        try: _ensure_cracker_dict(); pool += list(_CRACKER_NAMES)
        except Exception: pass
    try: pool += [x if isinstance(x, str) else x[0] for x in _names_cached()]
    except Exception: pass
    seen, sc = set(), []
    for n in pool:
        f = fold(n).replace(" ", "")
        if not f or f == qf or f in seen or abs(len(f) - len(qf)) > 3: continue
        seen.add(f)
        d = lev(qf, f, 2); jw = jaro_winkler(qf, f)
        if d <= (1 if len(qf) < 8 else 2) or jw >= 0.93: sc.append((-jw, n))
    sc.sort()
    return [n for _, n in sc[:limit]]

def smart_search(query, per_source=20, category=MODE_CRIME, on_progress=None, errors=None, deep=False):
    """Busca con operadores, puntúa la relevancia de cada resultado, aplica los filtros duros y completa con tu base local."""
    spec = parse_query(query)
    meta = {"spec": spec, "dropped_must": 0, "dropped_exc": 0, "local_added": 0, "suggest": []}
    if not spec["alts"]: return [], meta
    ids = set()
    for alt in spec["alts"]:
        raw = search_all(alt, per_source=per_source, category=category, on_progress=on_progress, errors=errors, deep=deep)
        ids |= set(persist_results(raw, alt, category=category))
    rows = aggregate_entities(ids)
    hs = _haystacks([r["id"] for r in rows]); out = []
    for r in rows:
        h = hs.get(r["id"], {})
        ent = {"name": r["name"], "aliases": h.get("aliases", []), "description": r.get("description") or "", "snips": h.get("snips", [])}
        ok, bad = _passes_hard(spec, ent)
        if not ok: meta["dropped_exc" if bad == "exc" else "dropped_must"] += 1; continue
        sc, why = max((relevance(a, ent) for a in spec["alts"]), key=lambda t: t[0])
        if sc >= 40: sc = min(100, sc + min(5, int(r.get("n_sources") or 0)))
        r["score"], r["why"], r["local"] = sc, why, False
        out.append(r)
    have = {r["id"] for r in out}
    for alt in spec["alts"]:
        for sc, why, it in local_fuzzy(alt, category, exclude=have):
            ok, bad = _passes_hard(spec, {"name": it["name"], "aliases": it["aliases"], "description": it["description"], "snips": []})
            if not ok: continue
            agg = aggregate_entities([it["id"]])
            if not agg: continue
            r = agg[0]; r["score"], r["why"], r["local"] = sc, why + " · de tu base", True
            out.append(r); have.add(it["id"]); meta["local_added"] += 1
    out.sort(key=lambda r: (-r["score"], -int(r.get("n_sources") or 0), -int(r.get("n_evidence") or 0)))
    if sum(1 for r in out if r["score"] >= 40) < 3: meta["suggest"] = did_you_mean(spec["alts"][0], category)
    return out, meta

TR_LANGS = ("es", "en", "pt")
_TR_READY = {"ok": False}

def _tr_hash(t): return hashlib.sha1((t or "").encode("utf-8", "replace")).hexdigest()

def _tr_ensure(c):
    if _TR_READY["ok"]: return
    c.execute("CREATE TABLE IF NOT EXISTS tr_cache (h TEXT NOT NULL, lang TEXT NOT NULL, src TEXT, out TEXT, ts REAL, PRIMARY KEY (h, lang))")
    c.commit(); _TR_READY["ok"] = True

def tr_lookup(texts, lang):
    """hash -> traducción, de lo que ya está en la caché."""
    hs = list({_tr_hash(t) for t in texts if t})
    out = {}
    if not hs: return out
    c = db_connect()
    try:
        _tr_ensure(c)
        for i in range(0, len(hs), 500):
            part = hs[i:i + 500]
            for r in c.execute("SELECT h, out FROM tr_cache WHERE lang=? AND h IN (%s)" % ",".join("?" * len(part)), [lang] + part):
                out[r[0]] = r[1]
    finally:
        c.close()
    return out

def _tr_store(rows, lang):
    if not rows: return
    c = db_connect()
    try:
        _tr_ensure(c)
        c.executemany("INSERT OR REPLACE INTO tr_cache(h, lang, src, out, ts) VALUES (?,?,?,?,?)",
                      [(_tr_hash(t), lang, src or "", o, time.time()) for t, o, src in rows])
        c.commit()
    finally:
        c.close()

def _tr_google(text, lang):
    raw = http_get("https://translate.googleapis.com/translate_a/single",
                   params={"client": "gtx", "sl": "auto", "tl": lang, "dt": "t", "q": text}, use_cache=False, retries=2, timeout=15)
    data = json.loads(raw)
    out = "".join(seg[0] for seg in data[0] if seg and seg[0])
    src = data[2] if len(data) > 2 and isinstance(data[2], str) else ""
    return out, src

def _tr_pieces(text, limit=3000):
    """Trozos cuya versión codificada en URL no pase de `limit` (el idioma chino ocupa ~9 bytes por carácter)."""
    out, cur = [], ""
    for line in (text or "").split("\n"):
        for piece in ([line] if len(urllib.parse.quote(line)) <= limit else _tg_chunks(line, 300)):
            cand = (cur + "\n" + piece) if cur else piece
            if cur and len(urllib.parse.quote(cand)) > limit: out.append(cur); cur = piece
            else: cur = cand
    if cur: out.append(cur)
    return out

def tr_text(text, lang):
    """Traduce un texto (con caché persistente). -> (traducción, idioma_origen, vino_de_caché)."""
    hit = tr_lookup([text], lang).get(_tr_hash(text))
    if hit is not None: return hit, "", True
    outs, src = [], ""
    for ch in _tr_pieces(text):
        o, s_ = _tr_google(ch, lang); outs.append(o); src = src or s_
    out = "\n".join(outs)
    _tr_store([(text, out, src)], lang)
    return out, src, False

def tr_batch(items, lang):
    """Traduce muchas frases cortas (la interfaz) en pocas peticiones; lo ya traducido sale de la caché."""
    res = [None] * len(items); hits = tr_lookup(items, lang); miss = []
    for i, t in enumerate(items):
        if not t or not t.strip(): res[i] = t
        elif _tr_hash(t) in hits: res[i] = hits[_tr_hash(t)]
        else: miss.append(i)
    if not miss: return res
    batches, cur, size = [], [], 0
    for i in miss:
        w = len(urllib.parse.quote(" ".join(items[i].split()))) + 3
        if cur and size + w > 3000: batches.append(cur); cur, size = [], 0
        cur.append(i); size += w
    if cur: batches.append(cur)
    def run(b):
        texts = [" ".join(items[i].split()) for i in b]
        try:
            out, src = _tr_google("\n".join(texts), lang)
            parts = out.split("\n")
            if len(parts) == len(texts): return [(i, p.strip(), src) for i, p in zip(b, parts)]
        except Exception:
            pass
        got = []
        for i, t in zip(b, texts):                # respaldo: de una en una
            try: o, s_ = _tr_google(t, lang); got.append((i, o, s_))
            except Exception: pass
        return got
    store = []
    with ThreadPoolExecutor(max_workers=4) as ex:
        for lst in ex.map(run, batches):
            for i, o, s_ in lst:
                if o: res[i] = o; store.append((items[i], o, s_))
    _tr_store(store, lang)
    return res

def api_translate(lang, items_json, kind=""):
    if lang not in TR_LANGS: return {"error": "idioma no válido"}
    if os.environ.get("OSINT_NO_EXTERNAL_TRANSLATE") == "1": return {"error": "traducción desactivada (OSINT_NO_EXTERNAL_TRANSLATE=1)"}
    try: items = json.loads(items_json)
    except (ValueError, TypeError): return {"error": "petición no válida"}
    if not isinstance(items, list) or len(items) > 400 or not all(isinstance(x, str) and len(x) <= 6000 for x in items):
        return {"error": "demasiados textos o demasiado largos"}
    try:
        if kind == "msg":
            out = []
            for t in items:
                try: out.append(tr_text(t, lang)[0] if t.strip() else t)
                except Exception: out.append(None)
        else:
            out = tr_batch(items, lang)
    except Exception as e:
        return {"error": "no se pudo traducir: " + str(e)[:160]}
    return {"out": out, "fail": sum(1 for o, t in zip(out, items) if o is None and t and t.strip())}

def _tr_export(rows, qs):
    """Para JSON/CSV: traducciones ya guardadas y, con traducir=1, las que falten (solo otros alfabetos, con tope de tiempo)."""
    lang = (qs.get("lang", [""])[0] or "").lower()
    if lang not in TR_LANGS: return None, {}
    texts = [(r.get("text") or "") for r in rows]
    cache = tr_lookup(texts, lang)
    if qs.get("traducir", [""])[0] == "1" and os.environ.get("OSINT_NO_EXTERNAL_TRANSLATE") != "1":
        need, seen = [], set()
        for t in texts:
            h = _tr_hash(t) if t else None
            if h and h not in cache and h not in seen and _text_script(t): seen.add(h); need.append(t)
        need = need[:300]
        if need:
            ex = ThreadPoolExecutor(max_workers=4)
            try:
                futs = [ex.submit(tr_text, t, lang) for t in need]
                for _ in _iter_done(futs, 45): pass
            finally:
                ex.shutdown(wait=False, cancel_futures=True)
            cache = tr_lookup(texts, lang)
    return lang, cache

_STIX_NS = uuid.UUID("5d3f4c2e-8b61-4f6a-9a53-2b7e0f6c1d11")

def _stix_time(x=None):
    try:
        d = datetime.fromisoformat(str(x).replace("Z", "+00:00")) if x else datetime.now(timezone.utc)
        if d.tzinfo is None: d = d.replace(tzinfo=timezone.utc)
        d = d.astimezone(timezone.utc)
    except Exception:
        d = datetime.now(timezone.utc)
    return d.strftime("%Y-%m-%dT%H:%M:%S.") + "%03dZ" % (d.microsecond // 1000)

def stix_bundle(eids):
    """Bundle STIX 2.1 (importable en MISP / OpenCTI) con las entidades indicadas, sus alias, fuentes y señalamientos."""
    objs, now = [], _stix_time()
    for eid in list(eids)[:300]:
        r = get_entity(int(eid))
        if not r: continue
        e = r["entity"]; cyber = e.get("category") == MODE_CYBER
        typ = "intrusion-set" if cyber else "threat-actor"
        sid = typ + "--" + str(uuid.uuid5(_STIX_NS, typ + ":" + str(e["id"])))
        created = _stix_time(e.get("created_at"))
        o = {"type": typ, "spec_version": "2.1", "id": sid, "created": created, "modified": created, "name": e["name"],
             "labels": ["osint", e.get("category") or "crime"]}
        if e.get("description"): o["description"] = str(e["description"])[:2000]
        al = sorted({a["alias"] for a in r["aliases"] if a.get("alias") and a["alias"].lower() != e["name"].lower()})
        if al: o["aliases"] = al[:30]
        if not cyber: o["threat_actor_types"] = ["criminal"] if e.get("type") == "person" else ["crime-syndicate"]
        refs = []
        if e.get("wikidata_qid"):
            refs.append({"source_name": "wikidata", "external_id": e["wikidata_qid"], "url": "https://www.wikidata.org/wiki/" + e["wikidata_qid"]})
        for ev in r["evidence"][:50]:
            if ev.get("url"):
                ref = {"source_name": ev.get("source") or "osint", "url": ev["url"]}
                if ev.get("title"): ref["description"] = str(ev["title"])[:200]
                refs.append(ref)
        if refs: o["external_references"] = refs
        if e.get("country"): o["x_osint_country"] = e["country"]
        objs.append(o)
        for sc in r["sanctions"]:
            txt = " · ".join(x for x in (sc.get("list_name"), sc.get("program"), sc.get("listed_date")) if x)
            if not txt: continue
            note = {"type": "note", "spec_version": "2.1", "created": now, "modified": now, "content": "Señalamiento: " + txt,
                    "id": "note--" + str(uuid.uuid5(_STIX_NS, "sanction:%s:%s" % (e["id"], txt))), "object_refs": [sid]}
            if sc.get("source_url"): note["external_references"] = [{"source_name": sc.get("list_name") or "lista", "url": sc["source_url"]}]
            objs.append(note)
    return {"type": "bundle", "id": "bundle--" + str(uuid.uuid4()), "objects": objs}

def suggest_queries(q, mode, limit=8):
    """Sugerencias para el buscador: búsquedas recientes, entidades guardadas, nombres del diccionario y ejemplos."""
    q = " ".join((q or "").split())[:60].replace("%", "").replace("_", "")
    if len(q) < 2: return []
    ql, out, seen = q.lower(), [], set()
    def add(t, k):
        key = (t or "").lower()
        if not key or key in seen: return
        seen.add(key); out.append({"t": t, "k": k})
    like, pre = "%" + q + "%", q + "%"
    c = db_connect()
    try:
        for r in c.execute("SELECT DISTINCT query FROM searches WHERE category=? AND query LIKE ? ORDER BY id DESC LIMIT 5", (mode, like)): add(r[0], "reciente")
        for r in c.execute("SELECT name FROM entities WHERE category=? AND name LIKE ? ORDER BY (name LIKE ?) DESC, length(name) LIMIT 8", (mode, like, pre)): add(r[0], "entidad")
    finally:
        c.close()
    if mode == MODE_CYBER:
        try:
            _ensure_cracker_dict()
            for n in [n for n in _CRACKER_NAMES if n.lower().startswith(ql)][:5] + [n for n in _CRACKER_NAMES if ql in n.lower()][:5]: add(n, "diccionario")
        except Exception:
            pass
    for items in EXAMPLES.get(mode, {}).values():
        for it in items:
            if ql in it.lower(): add(it, "ejemplo")
    out.sort(key=lambda d: (not d["t"].lower().startswith(ql)))
    return out[:limit]

def local_matches(q, cap=10000):
    """Cuántas cosas de tu base local de Telegram coinciden con la búsqueda (tope para que sea rápido)."""
    like = "%" + q.replace("%", "").replace("_", "") + "%"
    c = db_connect()
    try:
        n_msg = c.execute("SELECT COUNT(*) FROM (SELECT 1 FROM tg_messages WHERE text LIKE ? LIMIT ?)", (like, cap + 1)).fetchone()[0]
        n_ioc = c.execute("SELECT COUNT(*) FROM (SELECT 1 FROM tg_iocs WHERE value LIKE ? GROUP BY kind, value LIMIT ?)", (like, cap + 1)).fetchone()[0]
        n_ch = c.execute("SELECT COUNT(*) FROM tg_channels WHERE username LIKE ? OR IFNULL(title,'') LIKE ? OR IFNULL(group_name,'') LIKE ?", (like, like, like)).fetchone()[0]
    except sqlite3.Error:
        return None
    finally:
        c.close()
    return {"msgs": n_msg, "iocs": n_ioc, "chans": n_ch, "cap": cap}

def _local_box(q):
    m = local_matches(q)
    if not m: return ""
    fm = lambda n: (format(m["cap"], ",") + "+") if n > m["cap"] else format(n, ",")
    qe = urllib.parse.quote(q)
    if not (m["msgs"] or m["iocs"] or m["chans"]):
        return '<div class="localbox muted">🗄️ En tu base local de Telegram no hay coincidencias con <b>' + html.escape(q) + '</b>.</div>'
    parts = []
    if m["msgs"]: parts.append('<a href="/telegram?q=' + qe + '#mensajes">💬 <b>' + fm(m["msgs"]) + '</b> mensajes</a>')
    if m["iocs"]: parts.append('<a href="/telegram?ioc_q=' + qe + '#iocs">🧬 <b>' + fm(m["iocs"]) + '</b> IOCs</a>')
    if m["chans"]: parts.append('<a href="/telegram?grupo=' + qe + '#ficha">📡 <b>' + fm(m["chans"]) + '</b> canales</a>')
    return '<div class="localbox">🗄️ <b>En tu base local</b> para «' + html.escape(q) + '»: ' + " · ".join(parts) + '</div>'

_SEARCH_CACHE = {}
_SEARCH_CACHE_TTL = 600

def _sources_panel(mode, report, errors, elapsed):
    err_map = {s: m for s, m in errors}
    rows, n_ok, n_bad = [], 0, 0
    for slug, o in SOURCES.items():
        if not (o.enabled and o.applies(mode)): continue
        dd = _SRC_DEAD.get(slug)
        if dd and dd[0] > time.time() and slug not in report and slug not in err_map:
            rows.append("<tr><td>" + html.escape(o.name) + "</td><td>⏸</td><td>—</td><td>—</td><td class=\"muted\">desactivada 24 h: " + html.escape(truncate(dd[1], 90)) + "</td></tr>"); continue
        r = report.get(slug)
        err = err_map.get(slug) or (r and r.get("err"))
        if r and not err:
            n_ok += 1; est = '<span class="ok">✓</span>'; n = format(r["n"], ","); dt = "%.1f s" % r["dt"]; note = ""
        elif err:
            n_bad += 1; est = '<span class="bad">✗</span>'; n = format(r["n"], ",") if r else "—"; dt = ("%.1f s" % r["dt"]) if r else "—"
            note = html.escape(truncate(str(err), 120))
        else:
            est = "—"; n = "—"; dt = "—"; note = ""
        rows.append("<tr><td>" + html.escape(o.name) + "</td><td>" + est + "</td><td>" + n + "</td><td>" + dt + '</td><td class="muted">' + note + "</td></tr>")
    return ('<details class="srcpanel"><summary>📡 Fuentes consultadas: <b>' + str(n_ok) + '</b> ✓ · <b>' + str(n_bad) + '</b> ✗ · ' +
            ("%.1f" % elapsed) + ' s</summary><table class="gtable"><tr><th>Fuente</th><th>Estado</th><th>Resultados</th><th>Tiempo</th><th>Detalle</th></tr>' +
            "".join(rows) + '</table></details>')

def _meta_html(meta, q_raw, mode, deep):
    sp = meta.get("spec") or {}; parts = []
    dn = (meta.get("dropped_must") or 0) + (meta.get("dropped_exc") or 0)
    if dn:
        why = []
        if sp.get("phrases"): why.append("frase exacta")
        if sp.get("must"): why.append("palabras obligatorias (+)")
        if sp.get("exclude"): why.append("exclusiones (-)")
        parts.append("🔎 Se descartaron <b>" + str(dn) + "</b> resultados que no cumplían tus filtros (" + ", ".join(why) + ").")
    if meta.get("local_added"):
        parts.append("📚 Se añadieron <b>" + str(meta["local_added"]) + "</b> coincidencias de tu propia base que las fuentes no devolvieron esta vez.")
    if meta.get("suggest"):
        parts.append("¿Quisiste decir: " + " · ".join('<a href="/buscar?q=' + _qe(x) + '&mode=' + mode + '">' + html.escape(x) + '</a>' for x in meta["suggest"]) + "?")
    if not deep:
        parts.append('<a class="pill" href="/buscar?q=' + _qe(q_raw) + '&mode=' + mode + '&profunda=1&refrescar=1">🔬 Búsqueda profunda</a> '
                     '<span class="muted">más resultados por fuente y más variantes del nombre (tarda más)</span>')
    helpbox = ('<details class="opshelp"><summary>⌨️ Cómo afinar la búsqueda</summary><ul>'
               '<li><code>"el chapo"</code> frase exacta (obligatoria)</li><li><code>+sinaloa</code> esa palabra tiene que salir · <code>-guzman</code> excluir</li>'
               '<li><code>lockbit OR conti</code> varias alternativas a la vez</li><li><code>pais:MX tipo:org senalado:si</code> filtros</li>'
               '<li>Acepta erratas (<i>lokbit</i>), cirílico/árabe (<i>Лазарус</i>) y números por letras (<i>n0name</i>).</li></ul></details>')
    return ('<div class="metabox">' + "<br>".join(parts) + '</div>' if parts else "") + helpbox

def web_search(q, mode=MODE_CRIME, fresh=False, texto=False, deep=False):
    if not q: return web_home(mode)
    q_raw = q
    q, preset = parse_operators(q)
    if not q: return web_home(mode)
    ioc = None if texto else classify_ioc(q)
    if ioc:                                   # indicador: se mira en tu base local y se ofrecen pivotes (no se consultan fuentes de entidades)
        sform = (f'<form class="searchbar" method="get" action="/buscar"><input type="hidden" name="mode" value="{mode}">'
                 f'<input name="q" value="{html.escape(q_raw, quote=True)}" autocomplete="off"><button>Buscar</button></form>')
        note = ('<p class="muted">Se ha tratado como indicador, así que no se consultan las fuentes de entidades. '
                '<a href="/buscar?q=' + _qe(q_raw) + '&mode=' + mode + '&texto=1">Buscarlo también como texto →</a></p>')
        return web_page("Indicador", sform + _ioc_card(*ioc) + note + pivot_html(q, mode, ioc[0], ioc[1]).replace("<details class=\"pivots\">", "<details class=\"pivots\" open>"), mode=mode)
    ckey = (" ".join(q_raw.lower().split()), mode, bool(deep))
    hit = _SEARCH_CACHE.get(ckey)
    if hit and not fresh and time.time() - hit[0] < _SEARCH_CACHE_TTL:
        mins = max(1, int((time.time() - hit[0]) / 60))
        note = ('<div class="notice dict">⚡ Resultado guardado hace ' + str(mins) + ' min (no se volvió a consultar). '
                '<a href="/buscar?q=' + urllib.parse.quote(q) + '&mode=' + mode + '&refrescar=1">↻ Actualizar ahora</a></div>')
        return web_page(f"Buscar · {mode}", note + hit[1], mode=mode)
    errors, report, t_start = [], {}, time.time()
    def _prog(slug, n, dt, err):
        r_ = report.setdefault(slug, {"n": 0, "dt": 0.0, "err": None})
        r_["n"] += n; r_["dt"] = max(r_["dt"], dt)
        if err: r_["err"] = err
    try: rows, meta = smart_search(q, per_source=(60 if deep else 20), category=mode, on_progress=_prog, errors=errors, deep=deep)
    except Exception as e:
        return web_page("Error", f'<p>Error: {html.escape(str(e))}</p>', mode=mode)
    elapsed = time.time() - t_start
    panel_html = _sources_panel(mode, report, errors, elapsed)
    local_html = _local_box(q)
    meta_html = _meta_html(meta, q_raw, mode, deep)
    err_html = ""
    if errors:
        slow, gone, other = [], [], []
        for s_, m_ in errors:
            nm = html.escape(SOURCES.get(s_, Source()).name)
            if "sin respuesta" in m_: slow.append(nm)
            elif _is_dead_err(m_): gone.append(nm + " (" + html.escape(truncate(m_, 70)) + ")")
            else: other.append("<li><b>" + nm + "</b>: " + html.escape(truncate(m_, 140)) + "</li>")
        if slow:
            err_html += ('<div class="notice dict">⏳ <b>Lentas</b> (siguen cargando en segundo plano y lo que traigan se guarda): ' + ", ".join(slow) +
                         '. <a href="/buscar?q=' + _qe(q_raw) + '&mode=' + mode + '&refrescar=1">↻ Actualizar</a> en 1-2 min.</div>')
        if gone:
            err_html += '<div class="notice dict">🔗 <b>URL cambiada o retirada por la fuente</b> (se saltan 24 h): ' + "; ".join(gone) + '</div>'
        if other:
            err_html += '<div class="notice err">⚠ ' + str(len(other)) + ' fuente(s) fallaron — esto NO significa "sin resultados" en ellas:<ul>' + "".join(other) + '</ul></div>'
    dead = [SOURCES[sl].name for sl, (until_, _m) in _SRC_DEAD.items() if until_ > time.time() and sl in SOURCES and SOURCES[sl].applies(mode)]
    if dead: err_html += '<p class="muted">⏸ Desactivadas temporalmente (URL retirada): ' + html.escape(", ".join(dead)) + '.</p>'
    try:
        extras = cracker_dict_expand(q)
        dict_html = (f'<div class="notice dict">🧠 Diccionario: +{len(extras)} variantes '
                     f'para <b>{html.escape(q)}</b> (con/sin espacio, snake_case…)</div>') if extras else ""
    except Exception:
        dict_html = ""
    if not rows:
        return web_page(f"Sin resultados · {q}",
                        err_html + dict_html + panel_html + local_html + meta_html +
                        f'<p class="muted">Sin resultados para <b>{html.escape(q)}</b> en modo {mode}.</p>' + pivot_html(q, mode).replace("<details class=\"pivots\">", "<details class=\"pivots\" open>"),
                        mode=mode)
    is_cyber = mode == MODE_CYBER
    legend_html = ""
    if is_cyber:
        annotate_cyber_kinds(rows)
        legend_html = cyber_legend_html(Counter(r.get("kind") for r in rows if r.get("kind")))
    cards = []
    for i_, r in enumerate(rows):
        tipo_cls = "person" if r["type"] == "person" else ("org" if r["type"] == "org" else "")
        geo = f' <span class="tag">🌍 {html.escape(r["country"])}</span>' if r.get("country") else ""
        sanc = f' <span class="tag sanc">{r["n_sanctions"]} señalamientos</span>' if r.get("n_sanctions") else ""
        cat_cls = "cyber" if r.get("category") == MODE_CYBER else "crime"
        kcard = kind_css(r.get("kind"))
        ktag = kind_tag_html(r.get("kind"))
        relchip = (f' <span class="tag rel" title="{html.escape(r.get('why') or '', quote=True)}">🎯 {r.get('score', 100)}%</span>' + (' <span class="tag">📚 de tu base</span>' if r.get("local") else ""))
        cards.append(f"""
        <div class="card {'cyber' if is_cyber else ''}{kcard}" data-i="{i_}" data-id="{r['id']}" data-name="{html.escape(r['name'].lower(), quote=True)}"
             data-nm="{html.escape(r['name'], quote=True)}" data-type="{html.escape(r['type'], quote=True)}" data-country="{html.escape(r.get('country') or '', quote=True)}"
             data-src="{r['n_sources']}" data-ev="{r['n_evidence']}" data-sanc="{r.get('n_sanctions') or 0}" data-score="{r.get('score', 100)}">
          <span class="tag {cat_cls}">{html.escape(r.get('category','crime'))}</span> {ktag}
          <a href="/e/{r['id']}"><b>{html.escape(r['name'])}</b></a>
          <span class="tag {tipo_cls}">{html.escape(r['type'])}</span>
          <span class="tag src">{r['n_sources']} fuentes</span>
          <span class="tag">{r['n_evidence']} evidencias</span>{sanc}{geo}{relchip}
          <div class="muted" style="margin-top:.4rem">{html.escape(truncate(r.get('description') or '', 240))}</div>
        </div>""")
    tipos = sorted({r["type"] for r in rows}); paises = sorted({r.get("country") for r in rows if r.get("country")})
    ops_html = ('<p class="muted">Filtros del buscador: ' + " · ".join(html.escape({"country": "país", "type": "tipo", "sanc": "señalado"}.get(k_, k_) + "=" + ("sí" if v_ is True else "no" if v_ is False else str(v_))) for k_, v_ in preset.items()) + '</p>') if preset else ""
    toolbar = ('<div class="rtools" id="rtools" data-preset="' + html.escape(json.dumps(preset), quote=True) + '"><input id="rf-q" placeholder="Filtrar estos resultados…" autocomplete="off">'
               '<select id="rf-type"><option value="">Todos los tipos</option>' + "".join('<option>' + html.escape(t_) + '</option>' for t_ in tipos) + '</select>'
               '<select id="rf-country"><option value="">Todos los países</option>' + "".join('<option>' + html.escape(c_) + '</option>' for c_ in paises) + '</select>'
               '<label><input type="checkbox" id="rf-sanc"> con señalamientos</label>'
               '<select id="rf-rel" title="Oculta lo poco relevante para tu búsqueda"><option value="80">Relevancia: exacta (80+)</option><option value="60">alta (60+)</option>'
               '<option value="40" selected>media (40+)</option><option value="0">mostrar todo</option></select>'
               '<select id="rf-sort"><option value="">Orden: relevancia</option><option value="src">Más fuentes</option>'
               '<option value="ev">Más evidencias</option><option value="name">Nombre A–Z</option></select>'
               '<span class="muted" id="rf-count"></span><span class="muted" id="rf-low"></span>'
               '<span class="rexp">⬇ <a href="#" id="rx-json">JSON</a> <a href="#" id="rx-csv">CSV</a> '
               '<a href="/exportar/stix?ids=' + ",".join(str(r["id"]) for r in rows[:300]) + '" id="rx-stix" title="Bundle STIX 2.1 (MISP / OpenCTI)">STIX 2.1</a> '
               '<a href="/exportar/md?mode=' + mode + '&q=' + _qe(q) + '&ids=' + ",".join(str(r["id"]) for r in rows[:50]) + '" id="rx-md" data-base="/exportar/md?mode=' + mode + '&q=' + _qe(q) +
               '&ids=" title="Informe en Markdown para pegar en tu informe">Markdown</a></span></div>')
    body = (f'<form class="searchbar" method="get" action="/buscar">'
            f'<input type="hidden" name="mode" value="{mode}">'
            f'<input name="q" value="{html.escape(q_raw, quote=True)}" autocomplete="off">'
            f'<button>Buscar</button></form>'
            f'{err_html}{dict_html}{legend_html}{local_html}{ops_html}{meta_html}'
            f'<p class="muted">{len(rows)} entidades · modo {mode}. '
            f'<a href="/historial">Ver historial completo</a></p>'
            f'{panel_html}{pivot_html(q, mode)}'
            f'<div class="notice">{html.escape(DISCLAIMER)}</div>' + toolbar + '<div id="rlist">' + "".join(cards) + '</div>')
    if len(_SEARCH_CACHE) > 60: _SEARCH_CACHE.clear()
    _SEARCH_CACHE[ckey] = (time.time(), body)
    return web_page(f"Buscar · {mode}", body, mode=mode)

def web_entity(eid):
    r = get_entity(eid)
    if not r: return web_page("No encontrado", "<p>No encontrado.</p>")
    e = r["entity"]
    mode = MODE_CYBER if e.get("category") == MODE_CYBER else MODE_CRIME
    is_cyber = mode == MODE_CYBER
    cat_cls = "cyber" if is_cyber else "crime"
    tipo_cls = "person" if e["type"] == "person" else ("org" if e["type"] == "org" else "")
    kind = (classify_cyber(e["name"], e.get("description"), {ev["source"] for ev in r["evidence"]})
            if is_cyber else None)
    kcls = kind_css(kind)
    ktag = kind_tag_html(kind)
    head = (f'<h2><span class="tag {cat_cls}">{html.escape(e.get("category","crime"))}</span> {ktag}'
            f'<span class="notr">{html.escape(e["name"])}</span> '
            f'<span class="tag {tipo_cls}">{html.escape(e["type"])}</span></h2>'
            f'<div class="notice">{html.escape(DISCLAIMER)}</div>')
    meta = []
    if e.get("description"): meta.append(f'<p>{html.escape(e["description"])}</p>')
    if e.get("country"): meta.append(f'<p class="muted">País: {html.escape(e["country"])}</p>')
    qid = e.get("wikidata_qid") or ""
    if re.fullmatch(r"Q\d+", qid):
        meta.append(f'<p class="muted">Wikidata: {_a("https://www.wikidata.org/wiki/" + qid, qid)}</p>')
    aliases_html = ""
    if r["aliases"]:
        items = "".join(f'<span class="pill">{html.escape(a["alias"])}</span>' for a in r["aliases"][:30])
        aliases_html = f'<h3 class="{cat_cls}">Aliases</h3><div>{items}</div>'
    sanc_html = ""
    if r["sanctions"]:
        sanc_html = f'<h3 class="{cat_cls}">Señalamientos</h3><ul>'
        for s in r["sanctions"][:50]:
            sanc_html += f'<li><b>{html.escape(s["list_name"] or "")}</b> — {html.escape(s["program"] or "")}</li>'
        sanc_html += "</ul>"
    cooc_html = ""
    if r["cooccurrence"]:
        cooc_html = f'<h3 class="{cat_cls}">Coocurrencias</h3><div>'
        for co in r["cooccurrence"][:30]:
            cooc_html += (f'<div class="card {"cyber" if is_cyber else ""}">'
                          f'<span class="tag src">{co["n"]} coincidencias</span> '
                          f'<a href="/e/{co["id"]}">{html.escape(co["name"])}</a> '
                          f'<span class="muted">({html.escape(co["type"])})</span></div>')
        cooc_html += "</div>"
    by_src: dict = {}
    for ev in r["evidence"]: by_src.setdefault(ev["source"], []).append(ev)
    src_html = ""
    if by_src:
        src_html = f'<h3 class="{cat_cls}">Fuentes</h3>'
        for src, items in by_src.items():
            src_name = SOURCES.get(src, Source()).name
            src_html += f'<h4>{html.escape(src_name)} · {len(items)}</h4>'
            for ev in items[:60]:
                src_html += (f'<div class="srcblock {"cyber" if is_cyber else ""}{kcls}">'
                             f'<div class="t">{html.escape(truncate(ev["title"] or "", 180))}</div>')
                if ev.get("snippet"):
                    src_html += f'<div class="s">{html.escape(truncate(ev["snippet"], 300))}</div>'
                if safe_url(ev.get("url")):
                    src_html += f'<div class="u">{_a(ev["url"], ellipsize_mid(ev["url"], 90))}</div>'
                src_html += '</div>'
    grp_pill = (f'<a class="pill" href="/telegram?grupo={urllib.parse.quote(e["name"])}#ficha">🕰️ Historia del grupo</a> '
                if is_cyber else "")
    dossier_btn = (f'<p style="margin-top:1rem">{grp_pill}<a class="pill" href="/dossier/{int(eid)}">📄 Dossier HTML</a> <a class="pill" href="/exportar/stix?ids={int(eid)}">⬇ STIX 2.1</a> <a class="pill" href="/exportar/md?ids={int(eid)}&mode={mode}">⬇ Markdown</a> <button type="button" class="wstar" data-id="{int(eid)}" title="Añadir a seguimiento">☆</button> ' +
                   _clear_form("entidad", "🗑 Borrar esta entidad", "¿Borrar esta entidad y todas sus evidencias?", back="/?mode=" + mode,
                               id=eid) + '</p>')
    body = head + "".join(meta) + aliases_html + sanc_html + cooc_html + src_html + dossier_btn + pivot_html(e["name"], e.get("category") or mode)
    return web_page(e["name"], body, mode=mode)

WEB_CSP = (
    "default-src 'self'; "
    "script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; "
    "style-src 'self' 'unsafe-inline'; "
    "img-src 'self' data: blob:; "
    "connect-src 'self' https://cdn.jsdelivr.net "
    "https://translate.googleapis.com https://api.mymemory.translated.net; "
    "font-src 'self' data:; "
    "object-src 'none'; "
    "frame-ancestors 'none'; "
    "base-uri 'self'; "
    "form-action 'self'"
)
WEB_PERMISSIONS_POLICY = "geolocation=(), microphone=(), camera=(), payment=(), usb=()"

def _parse_scan_params(g):
    """Páginas, hilos, pausa y modo del formulario (sin topes: 0 = todas/todos; 'otro' = número escrito)."""
    pg = g("paginas", "0").lower()
    if pg == "otro": pg = g("paginas_otro", "0")
    pages = int(float(pg)) if pg.replace(".", "", 1).isdigit() else 0
    hl = g("hilos", "0").lower()
    if hl == "otro": hl = g("hilos_otro", "0")
    workers = int(float(hl)) if hl.replace(".", "", 1).isdigit() else 0
    ps = g("pausa", "0")
    if ps == "otro": ps = g("pausa_otro", "0")
    try: pausa = max(0.0, float(ps.replace(",", ".")))
    except ValueError: pausa = 0.0
    modo = g("modo", "incremental")
    if modo not in ("incremental", "forzar", "profundo", "errores", "lista"): modo = "incremental"
    return pages, workers, pausa, modo

class WebHandler(BaseHTTPRequestHandler):
    def _send(self, code, data=b"", ctype="text/html; charset=utf-8", extra=None):
        try:
            self.send_response(code)
            if data or code == 200:
                self.send_header("Content-Type", ctype)
            for k_, v_ in (extra or {}).items(): self.send_header(k_, v_)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Connection", "close")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("X-Frame-Options", "DENY")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("Content-Security-Policy", WEB_CSP)
            self.send_header("Permissions-Policy", WEB_PERMISSIONS_POLICY)
            self.end_headers()
            if data: self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError):
            self.close_connection = True
    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query)
        mode = qs.get("mode", [MODE_CRIME])[0]
        if mode not in (MODE_CRIME, MODE_CYBER): mode = MODE_CRIME
        try:
            if parsed.path == "/": out = web_home(mode)
            elif parsed.path == "/fuentes": out = web_sources_page()
            elif parsed.path == "/telegram": out = web_telegram_panel(qs)
            elif parsed.path in ("/grupos", "/grupo", "/mensajes", "/escaner"): out = ("redirect", _legacy_redirect(parsed.path, qs))
            elif parsed.path == "/api/mensajes": out = api_feed(qs)
            elif parsed.path == "/api/iocs": out = api_iocs(qs)
            elif parsed.path == "/iocs.csv": out = csv_iocs(qs)
            elif parsed.path == "/iocs.txt": out = txt_iocs(qs)
            elif parsed.path == "/api/escaner": out = api_scanner(qs)
            elif parsed.path == "/nombres": out = ("text/html; charset=utf-8", tg_names_fragment().encode("utf-8"))
            elif parsed.path == "/canales": out = ("text/html; charset=utf-8", tg_channels_fragment().encode("utf-8"))
            elif parsed.path == "/mensajes.csv": out = csv_feed(qs)
            elif parsed.path == "/historial":
                q_ = qs.get("q", [""])[0]
                m_ = qs.get("mode", [""])[0]
                if m_ not in (MODE_CRIME, MODE_CYBER): m_ = None
                try: page = max(1, int(qs.get("page", ["1"])[0]))
                except ValueError: page = 1
                out = web_history_page(query=q_ or None, mode=m_, page=page)
            elif parsed.path.startswith("/historial/"):
                try:
                    sid = int(parsed.path.rsplit("/", 1)[-1])
                    out = web_history_detail(sid)
                except ValueError:
                    out = web_page("Error", "<p>ID inválido.</p>")
            elif parsed.path == "/buscar": out = web_search(qs.get("q", [""])[0], mode, fresh=qs.get("refrescar", [""])[0] == "1", texto=qs.get("texto", [""])[0] == "1", deep=qs.get("profunda", [""])[0] == "1")
            elif parsed.path == "/api/sugerir":
                out = ("application/json; charset=utf-8", json.dumps(suggest_queries(qs.get("q", [""])[0], mode), ensure_ascii=False).encode("utf-8"))
            elif parsed.path == "/exportar/stix":
                ids = []
                for x in qs.get("ids", [""])[0].split(",")[:300]:
                    if x.strip().isdigit(): ids.append(int(x))
                out = ("application/stix+json;version=2.1; charset=utf-8", json.dumps(stix_bundle(ids), ensure_ascii=False, indent=1).encode("utf-8"),
                       {"Content-Disposition": 'attachment; filename="osint_stix21.json"'})
            elif parsed.path == "/herramientas": out = web_tools(mode)
            elif parsed.path == "/seguimiento": out = web_watch(mode)
            elif parsed.path == "/seguimiento.csv": out = csv_watch()
            elif parsed.path == "/lote": out = web_batch(mode)
            elif parsed.path == "/api/seguidos": out = ("application/json; charset=utf-8", json.dumps(watch_ids()).encode("utf-8"))
            elif parsed.path == "/api/buscar":
                out = ("application/json; charset=utf-8", json.dumps(api_buscar(qs.get("q", [""])[0], mode), ensure_ascii=False).encode("utf-8"))
            elif parsed.path == "/exportar/md":
                ids = [int(x) for x in qs.get("ids", [""])[0].split(",")[:50] if x.strip().isdigit()]
                out = ("text/markdown; charset=utf-8", md_briefing(ids, qs.get("q", [""])[0][:120], mode).encode("utf-8"),
                       {"Content-Disposition": 'attachment; filename="informe_osint.md"'})
            elif parsed.path.startswith("/dossier/"):
                try:
                    eid = int(parsed.path.rsplit("/", 1)[-1])
                    doc = build_dossier_html(eid)
                    out = doc if doc is not None else web_page("Error", "<p>Entidad no encontrada.</p>")
                except ValueError: out = web_page("Error", "<p>ID inválido.</p>")
            elif parsed.path.startswith("/e/"):
                try:
                    eid = int(parsed.path.rsplit("/", 1)[-1])
                    out = web_entity(eid)
                except ValueError: out = web_page("Error", "<p>ID inválido.</p>")
            else:
                self._send(404); return
        except Exception as e:
            out = web_page("Error", f"<p>{html.escape(str(e))}</p>")
        if isinstance(out, tuple) and out[0] == "redirect":
            self._redirect(out[1]); return
        if isinstance(out, tuple): self._send(200, out[1], out[0], extra=(out[2] if len(out) > 2 else None))
        else: self._send(200, out.encode("utf-8"))
    def _redirect(self, location):
        try:
            self.send_response(303)
            self.send_header("Location", location)
            self.send_header("Content-Length", "0")
            self.send_header("Connection", "close")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("X-Frame-Options", "DENY")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("Content-Security-Policy", WEB_CSP)
            self.end_headers()
        except (BrokenPipeError, ConnectionResetError):
            self.close_connection = True
    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        try: ln = min(int(self.headers.get("Content-Length") or 0), 262144 if parsed.path == "/api/tr" else (32768 if parsed.path == "/seguir/nota" else 4096))
        except ValueError: ln = 0
        body = self.rfile.read(ln).decode("utf-8", "replace") if ln else ""
        form = urllib.parse.parse_qs(body)
        g = lambda k, d="": (form.get(k, [d])[0] or d).strip()
        if g("tok") != PANEL_TOKEN and self.headers.get("Sec-Fetch-Site") != "same-origin":
            page = web_page("Panel caducado", '<div class="notice err">La página caducó (el panel se reinició o es una copia antigua). '
                            '<a href="/telegram">Recarga el panel</a> e inténtalo de nuevo.</div>', mode=MODE_CYBER)
            self._send(403, page.encode("utf-8")); return
        try:
            if parsed.path == "/api/tr":
                self._send(200, json.dumps(api_translate(g("lang"), form.get("items", ["[]"])[0], g("kind")), ensure_ascii=False).encode("utf-8"),
                           "application/json; charset=utf-8"); return
            if parsed.path == "/seguir":
                self._send(200, json.dumps(watch_toggle(g("eid"))).encode("utf-8"), "application/json; charset=utf-8"); return
            if parsed.path == "/seguir/nota":
                self._send(200, json.dumps(watch_note(g("eid"), form.get("note", [""])[0], g("tag"))).encode("utf-8"), "application/json; charset=utf-8"); return
            if parsed.path == "/escaner/iniciar":
                pages, workers, pausa, modo = _parse_scan_params(g)
                if g("solo") == "lista": modo = "lista"           # botón «Escanear solo mi lista»
                if not tg_job_start(pages, workers, modo, g("descubiertos") == "1", pausa):
                    _FLASH["msg"] = "Ya hay un escaneo en marcha: espera a que termine o páralo."
            elif parsed.path == "/lista/agregar":
                nuevos, ya, mal = tg_list_add(g("nombres")[:60000])
                if not (nuevos or ya or mal):
                    _FLASH["msg"] = "Escribe al menos un nombre (uno por línea)."
                else:
                    msg = []
                    if nuevos: msg.append("✓ Añadidos " + str(len(nuevos)) + " a tu lista (" + os.path.basename(TG_CHANNELS_PATH) + "): " + ", ".join(nuevos[:8]) + ("…" if len(nuevos) > 8 else ""))
                    if ya: msg.append(str(len(ya)) + " ya estaban")
                    if mal: msg.append(str(len(mal)) + " descartados (vacíos, demasiado largos o con caracteres raros)")
                    if nuevos and g("escanear") == "1":
                        if tg_job_start(0, 0, "forzar", False, 0.0, targets=_list_expand(nuevos)): msg.append("escaneo de los nuevos en marcha")
                        else: msg.append("no se pudo escanear ahora: ya hay un escaneo en marcha")
                    _FLASH["msg"] = ". ".join(msg) + "."
            elif parsed.path == "/escaner/grupo":
                gname = g("grupo")[:80]
                if not gname or any(ord(ch) < 32 for ch in gname):
                    _FLASH["msg"] = "Escribe el nombre de un grupo o canal."
                    self._redirect("/telegram#escaner"); return
                pages, workers, pausa, modo = _parse_scan_params(g)
                started = tg_job_start(pages, workers, modo, False, pausa, grupo=gname)
                _FLASH["msg"] = (("Escaneo del grupo «" + gname + "» en marcha.") if started
                                 else "Ya hay un escaneo en marcha: espera a que termine o páralo.")
                self._redirect("/telegram?" + urllib.parse.urlencode({"grupo": gname}) + "#escaner"); return
            elif parsed.path == "/escaner/parar":
                tg_job_stop()
            elif parsed.path == "/canales/crear-lista":
                tg_create_channels_file()
            elif parsed.path == "/limpiar":
                n, txt = db_clear(g("scope"), form)
                _FLASH["msg"] = txt
                back = g("back") or "/telegram"
                if not back.startswith("/") or back.startswith("//") or "\\" in back or any(ord(ch) < 32 for ch in back):
                    back = "/telegram"
                self._redirect(back); return
            else:
                self._send(404); return
        except Exception:
            pass
        self._redirect("/telegram#escaner")
    def handle_one_request(self):
        try: super().handle_one_request()
        except (BrokenPipeError, ConnectionResetError):
            self.close_connection = True
    def log_message(self, *a): pass

_LOCAL_HOSTS = ("127.0.0.1", "localhost", "::1")

def _remote_web_blocked(host):
    """True (y muestra el error en rojo) si el host no es local y no se ha permitido expresamente."""
    if host in _LOCAL_HOSTS or os.environ.get("OSINT_ALLOW_REMOTE_WEB") == "1":
        return False
    cprint("  ✖ Por seguridad el panel web solo se permite en localhost (127.0.0.1).", color=C.RED, bold=True)
    cprint(f"    Has pedido el host '{host}': el panel NO tiene autenticación y expondría tu base de datos.", color=C.RED)
    cprint("    Si de verdad quieres exponerlo (red de confianza), define OSINT_ALLOW_REMOTE_WEB=1 y vuelve a lanzarlo.", color=C.RED)
    return True

def _pids_on_port(port):
    """PIDs que ESCUCHAN en el puerto TCP indicado (Linux por /proc, Windows con netstat, macOS con lsof)."""
    import subprocess
    pids = set()
    try:
        if os.name == "nt":
            out = subprocess.run(["netstat", "-ano", "-p", "TCP"], capture_output=True, text=True, timeout=15).stdout
            for ln in out.splitlines():
                f = ln.split()
                if len(f) >= 5 and f[3].upper() == "LISTENING" and f[1].rsplit(":", 1)[-1] == str(port): pids.add(int(f[4]))
        elif os.path.exists("/proc/net/tcp"):
            inodes = set()
            for fn in ("/proc/net/tcp", "/proc/net/tcp6"):
                try: lines = open(fn).read().splitlines()[1:]
                except OSError: continue
                for ln in lines:
                    f = ln.split()
                    if len(f) > 9 and f[3] == "0A" and int(f[1].rsplit(":", 1)[1], 16) == port: inodes.add(f[9])
            if inodes:
                for d in os.listdir("/proc"):
                    if not d.isdigit(): continue
                    try:
                        for fd in os.listdir("/proc/" + d + "/fd"):
                            lk = os.readlink("/proc/" + d + "/fd/" + fd)
                            if lk.startswith("socket:[") and lk[8:-1] in inodes: pids.add(int(d)); break
                    except OSError: continue
        else:
            out = subprocess.run(["lsof", "-ti", "tcp:" + str(port), "-sTCP:LISTEN"], capture_output=True, text=True, timeout=15).stdout
            pids = {int(x) for x in out.split() if x.isdigit()}
    except Exception:
        pass
    pids.discard(os.getpid())
    return pids

def _pid_cmdline(pid):
    import subprocess
    try:
        if os.path.exists("/proc/" + str(pid) + "/cmdline"):
            return open("/proc/" + str(pid) + "/cmdline", "rb").read().replace(b"\0", b" ").decode("utf-8", "replace")
        if os.name == "nt":
            return subprocess.run(["powershell", "-NoProfile", "-Command",
                                   "(Get-CimInstance Win32_Process -Filter \"ProcessId=" + str(int(pid)) + "\").CommandLine"],
                                  capture_output=True, text=True, timeout=20).stdout
        return subprocess.run(["ps", "-p", str(int(pid)), "-o", "command="], capture_output=True, text=True, timeout=10).stdout
    except Exception:
        return ""

def _pid_alive(pid):
    try: os.kill(pid, 0)
    except OSError: return False
    return True

def _free_port(port):
    """Cierra SOLO las copias de esta tool (OsintCrime) que ocupan el puerto. Cualquier otro programa se deja en paz."""
    import signal
    me = os.path.basename(globals().get("__file__", "OsintCrime.py")).lower()
    for pid in sorted(_pids_on_port(port)):
        cmd = _pid_cmdline(pid).lower()
        if "osintcrime" not in cmd and me not in cmd:
            cprint(f"  ⚠ El puerto {port} lo usa el proceso {pid} ({truncate(cmd.strip() or 'desconocido', 70)}), que no es esta tool: no lo cierro.", color=C.YEL)
            continue
        cprint(f"  ↻ Cerrando la copia anterior de la tool (PID {pid}) que ocupaba el puerto {port}…", color=C.YEL, bold=True)
        try: os.kill(pid, signal.SIGTERM)
        except OSError: continue
        for _ in range(20):
            if not _pid_alive(pid): break
            time.sleep(0.25)
        if _pid_alive(pid) and hasattr(signal, "SIGKILL"):
            try: os.kill(pid, signal.SIGKILL)
            except OSError: pass

def run_web(host="127.0.0.1", port=8765, open_browser=False):
    if _remote_web_blocked(host): return
    if host not in _LOCAL_HOSTS:
        cprint(f"  ⚠ Escuchando en {host}: el panel NO tiene autenticación y expone tu base. "
               f"Úsalo solo en redes de confianza.", color=C.YEL, bold=True)
    srv, first = None, port
    for intento in range(12):                        # si el puerto lo ocupa otra copia de la tool, se cierra y se reutiliza
        try:
            srv = ThreadingHTTPServer((host, port), WebHandler); break
        except OSError as e:
            if e.errno not in (98, 48, 10048, 10013): raise
            if intento == 0: _free_port(port)
            time.sleep(0.5)
    if srv is None and os.environ.get("OSINT_PORT_FALLBACK") == "1":      # opcional: buscar otro puerto libre
        for p_ in range(port + 1, port + 20):
            try: srv = ThreadingHTTPServer((host, p_), WebHandler); port = p_; break
            except OSError: pass
    if srv is None:
        cprint(f"  ✗ No se pudo usar el puerto {first}: lo ocupa otro programa que NO es esta tool (no lo cierro por seguridad). "
               f"Ciérralo tú o define OSINT_PORT_FALLBACK=1 para usar otro puerto.", color=C.RED, bold=True)
        return
    if port != first:
        cprint(f"  ⚠ El puerto {first} estaba ocupado. Uso el {port}.", color=C.YEL, bold=True)
    cprint(f"\n  Panel web v{APP_VERSION}: http://{host}:{port}", color=C.GRN, bold=True)
    cprint("  Ctrl+C para detener.", color=C.D)
    if os.environ.get("OSINT_NO_WARMUP") != "1": Thread(target=_warm_sources, daemon=True).start()
    if open_browser:
        try: webbrowser.open(f"http://{host}:{port}")
        except Exception: pass
    try: srv.serve_forever()
    except KeyboardInterrupt: cprint("\n  Panel detenido.", color=C.YEL)
    finally: srv.server_close()

def _run_export(fn, *a):
    """Ejecuta una exportación y muestra en rojo el motivo si la ruta no está permitida."""
    try: fn(*a)
    except ValueError as e: cprint(f"  {e}", color=C.RED)

def cli():
    p = argparse.ArgumentParser(prog="osint_crimen", description="OSINT Crimen + Cyber")
    p.add_argument("--web", action="store_true")
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=8765)
    p.add_argument("--buscar", metavar="QUERY")
    p.add_argument("--mode", choices=[MODE_CRIME, MODE_CYBER], default=MODE_CRIME)
    p.add_argument("--report", metavar="ID", type=int)
    p.add_argument("--dossier", nargs=2, metavar=("ID", "PATH"))
    p.add_argument("--export", metavar="PATH")
    p.add_argument("--export-graph", metavar="PATH")
    p.add_argument("--stats", action="store_true")
    p.add_argument("--download-opensanctions", action="store_true")
    p.add_argument("--download-un", action="store_true")
    p.add_argument("--download-ofac", action="store_true")
    p.add_argument("--watch", metavar="QUERY")
    p.add_argument("--watch-loop", action="store_true")
    p.add_argument("--watch-interval", type=int, default=3600)
    p.add_argument("--watch-list", action="store_true")
    p.add_argument("--dict-stats", action="store_true")
    p.add_argument("--dict-test", metavar="NAME")
    p.add_argument("--history", action="store_true", help="Muestra el historial de búsquedas")
    p.add_argument("--history-show", metavar="ID", type=int, help="Muestra el detalle de una búsqueda")
    p.add_argument("--history-export", metavar="PATH", help="Exporta el historial a JSON")
    p.add_argument("--history-delete", metavar="ID", type=int, help="Borra una búsqueda del historial")
    p.add_argument("--tg-update", action="store_true", help="Descarga pasiva de canales de Telegram públicos")
    p.add_argument("--tg-limit", type=int, default=0, help="Máx. canales por ejecución (0 = todos, sin límite)")
    p.add_argument("--tg-pages", type=int, default=0, help="Páginas por canal (0 = todas, hasta el principio del canal)")
    p.add_argument("--tg-workers", type=int, default=0, help="Hilos (0 = uno por canal, sin límite)")
    p.add_argument("--tg-backfill", action="store_true", help="Recorre hacia atrás aunque ya haya mensajes")
    p.add_argument("--tg-channel", action="append", metavar="CANAL", help="Solo este canal (repetible)")
    p.add_argument("--tg-import", action="store_true", help="Registra los canales de tg_channels.txt")
    p.add_argument("--tg-all", action="store_true", help="Con --tg-update: escanear TODOS los canales (sin límite)")
    p.add_argument("--tg-force", action="store_true", help="Con --tg-update: reintentar también vacíos / sin vista previa")
    p.add_argument("--tg-stats", action="store_true", help="Estado de la base de Telegram")
    p.add_argument("--group", metavar="NOMBRE", help="Historia de un grupo")
    p.add_argument("--groups", action="store_true", help="Lista de grupos con actividad")
    p.add_argument("--no-live", action="store_true", help="Con --group: no buscar en Telegram si no hay datos")
    p.add_argument("--tg-discover", metavar="NOMBRE", help="Busca de forma pasiva canales públicos de un grupo")
    p.add_argument("--tg-promote", type=int, metavar="N", help="Añade a la lista los N canales más citados en mensajes")
    p.add_argument("--feed", action="store_true", help="Ver mensajes de Telegram (alertas estilo Andrómeda)")
    p.add_argument("--iocs", action="store_true", help="Lista de IOCs y C2 extraídos de los mensajes")
    p.add_argument("--version", action="store_true", help="Muestra la versión del programa")
    p.add_argument("--clear", metavar="PANEL", help="Borra los datos de UN panel: tg_escaner, tg_mensajes, tg_iocs, tg_grupos, "
                   "tg_canales, base_crime, base_cyber, historial_crime, historial_cyber")
    p.add_argument("--yes", action="store_true", help="Con --clear: no pedir confirmación")
    p.add_argument("--db-compact", action="store_true", help="Compacta el archivo de la base (VACUUM) tras borrar datos")
    p.add_argument("--ioc-tipo", default="", help="ip/domain/url/hash/email/cve")
    p.add_argument("--ioc-c2", action="store_true", help="Solo candidatos a C2")
    p.add_argument("--ioc-limit", type=int, default=30, help="Cuántos mostrar (defecto 30)")
    p.add_argument("--feed-table", action="store_true", help="Mensajes en tabla (como la tabla de eventos)")
    p.add_argument("--feed-stats", action="store_true", help="Estadísticas de los mensajes")
    p.add_argument("--feed-group", metavar="GRUPO", default="", help="Filtrar por grupo")
    p.add_argument("--feed-channel", metavar="CANAL", default="", help="Filtrar por canal")
    p.add_argument("--feed-tipo", metavar="TIPO", default="", help="ddos/botnet/ransomware/malware/phishing/exploit/...")
    p.add_argument("--feed-q", metavar="TEXTO", default="", help="Buscar texto en los mensajes")
    p.add_argument("--feed-days", type=int, default=0, help="Solo los últimos N días")
    p.add_argument("--feed-limit", type=int, default=20, help="Cuántos mensajes mostrar (defecto 20)")
    p.add_argument("--feed-offset", type=int, default=0, help="Saltar los N primeros")
    p.add_argument("--feed-salud", action="store_true", help="Solo amenazas de salud")
    p.add_argument("--feed-energia", action="store_true", help="Solo amenazas de energía")
    p.add_argument("--feed-translate", action="store_true", help="Traducir al español (envía el texto a Google Translate)")
    p.add_argument("--feed-full", action="store_true", help="No recortar los mensajes largos")
    return p.parse_args()

def main():
    args = cli()
    if args.version:
        print(APP_NAME + " v" + APP_VERSION); return
    db_init()
    if args.stats:
        for cat in (MODE_CRIME, MODE_CYBER):
            print(f"\n[{cat}]")
            for k, v in db_stats(cat).items(): print(f"  {k:<12} {v:>10,}")
        return
    if args.dict_stats:
        st = cracker_dict_stats()
        for k, v in st.items(): print(f"{k}: {v}")
        return
    if args.dict_test:
        ex = cracker_dict_expand(args.dict_test)
        print(f"Variantes de '{args.dict_test}' ({len(ex)}):")
        for v in ex: print("  -", v)
        print(f"Score del texto: {cracker_dict_score(args.dict_test)}")
        return
    if args.history:
        print_history_summary(limit=100)
        return
    if args.history_show:
        print_history_detail(int(args.history_show))
        return
    if args.history_export:
        _run_export(history_export_json, args.history_export)
        return
    if args.history_delete:
        n = history_delete(search_id=int(args.history_delete))
        cprint(f"  Borradas {n} filas del historial.", color=C.GRN)
        return
    if args.tg_import:
        added, total = tg_import_channels()
        cprint(f"  {total} canales en {TG_CHANNELS_PATH} · {added} nuevos registrados.", color=C.GRN)
        return
    if args.tg_stats:
        for k, v in tg_stats().items(): print(f"{k}: {v}")
        return
    if args.tg_update:
        def _prog(canal, status, new, err):
            col = C.GRN if status == "ok" else (C.YEL if status in ("sin_preview", "vacio") else C.RED)
            cprint(f"  @{canal:<30} {status:<11} +{new}", color=col)
        s = tg_update(channels=args.tg_channel, pages=args.tg_pages, workers=args.tg_workers,
                      limit=None if (args.tg_all or not args.tg_limit) else args.tg_limit, backfill=args.tg_backfill,
                      force_all=args.tg_force, on_progress=_prog)
        cprint(f"\n  Resumen: {s}", color=C.GRN)
        return
    if args.clear:
        mp = {"base_crime": ("base_modo", {"mode": ["crime"]}), "base_cyber": ("base_modo", {"mode": ["cyber"]}),
              "historial_crime": ("historial_modo", {"mode": ["crime"]}), "historial_cyber": ("historial_modo", {"mode": ["cyber"]})}
        scope, form = mp.get(args.clear, (args.clear, {}))
        if scope not in _CLEAR_ALL or scope in ("msg_item", "ioc_item", "historial_item", "entidad"):
            cprint("  Panel no válido. Opciones: tg_escaner, tg_mensajes, tg_iocs, tg_grupos, tg_canales, base_crime, base_cyber, "
                   "historial_crime, historial_cyber", color=C.RED); return
        if not args.yes and input_prompt(f"  ¿Borrar los datos de '{args.clear}'? Escribe SI para confirmar > ") != "SI":
            cprint("  Cancelado.", color=C.YEL); return
        n, txt = db_clear(scope, form)
        cprint("  " + txt, color=C.GRN); return
    if args.db_compact:
        cc = db_connect(); cc.isolation_level = None; cc.execute("VACUUM"); cc.close()
        cprint("  Base compactada.", color=C.GRN); return
    if args.iocs:
        print_iocs({"grupo": args.feed_group}, {"tipo": args.ioc_tipo.lower(), "c2": args.ioc_c2, "q": args.feed_q}, args.ioc_limit)
        return
    if args.feed or args.feed_table or args.feed_stats:
        f = {"grupo": args.feed_group, "canal": args.feed_channel.lstrip("@"),
             "tipo": args.feed_tipo.lower() if args.feed_tipo.lower() in MSG_TIPOS else "",
             "q": args.feed_q, "days": args.feed_days or None, "salud": args.feed_salud, "energia": args.feed_energia}
        if args.feed_stats:
            print_tg_stats(f); return
        rows, total = tg_feed_query(f, args.feed_limit, args.feed_offset)
        if args.feed_table:
            print_tg_table(rows)
        else:
            for r in rows: print_tg_alert(r, translate=args.feed_translate, full=args.feed_full)
        cprint(f"\n  Mostrando {len(rows)} de {total} mensajes.", color=C.D)
        return
    if args.tg_discover:
        _print_discover_summary(tg_discover(args.tg_discover, force=True)); return
    if args.tg_promote:
        cprint(f"  {tg_promote_discovered(args.tg_promote)} canales añadidos como pendientes (usa --tg-update).", color=C.GRN)
        return
    if args.group:
        print_group_history(args.group, live=not args.no_live); return
    if args.groups:
        for key, d in tg_groups_overview(100):
            kind_cprint(_kind_of_name(d["display"]))
            cprint(f"{d['display']:<28} {d['canales']:>3} canales · {d['propios']:>6} propios · {d['menciones']:>6} menciones", color=C.WHT)
        return
    if args.watch_list:
        for s in watch_list():
            print(f"[{s.get('category','crime')}] {s.get('query','?'):<40} vistos={len(s.get('seen',[])):>5}")
        return
    if args.watch:
        if args.watch_loop:
            try:
                while True:
                    watch_run_once(args.watch, category=args.mode)
                    time.sleep(args.watch_interval)
            except KeyboardInterrupt: pass
        else: watch_run_once(args.watch, category=args.mode)
        return
    if args.dossier:
        try: eid = int(args.dossier[0])
        except ValueError:
            cprint("  ID inválido.", color=C.RED); return
        _run_export(generate_dossier, eid, args.dossier[1])
        return
    if args.export: _run_export(export_json, args.export); return
    if args.export_graph: _run_export(export_graphml, args.export_graph); return
    if args.buscar:
        errors = []
        rows = do_search(args.buscar, per_source=20, category=args.mode, errors=errors)
        print_search_results(rows, errors); return
    if args.report: print_entity_report(args.report); return
    if args.download_opensanctions: download_opensanctions(); return
    if args.download_un:
        try: cprint(f"  UN listo ({_download_cache('un', UN_CACHE_PATH, 180):,} bytes)", color=C.GRN)
        except Exception as e: cprint(f"  Error: {e}", color=C.RED)
        return
    if args.download_ofac:
        try: cprint(f"  OFAC listo ({_download_cache('ofac', OFAC_CACHE_PATH, 240):,} bytes)", color=C.GRN)
        except Exception as e: cprint(f"  Error: {e}", color=C.RED)
        return
    if args.web: run_web(args.host, args.port); return
    menu_loop()

if __name__ == "__main__":
    main()
