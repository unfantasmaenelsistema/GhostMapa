"""Genera el bloque de datos (RACKS) de ../index.html a partir de repos.json + datos manuales.
Uso:  gh repo list unfantasmaenelsistema --limit 300 --no-archived --json name,homepageUrl,description,isPrivate,isFork > repos.json
      python build.py
Solo toca lo que hay entre /*DATA-START*/ y /*DATA-END*/ en index.html."""
import json, re, pathlib

HERE = pathlib.Path(__file__).parent
repos = json.loads((HERE / "repos.json").read_text(encoding="utf8"))

ACA = "https://ghostacademy.unfantasmaenelsistema.com"
WEB = "https://www.unfantasmaenelsistema.com"
STORE = "https://ghostore.unfantasmaenelsistema.com"
ORG = "https://github.com/unfantasmaenelsistema"
CUR = ACA + "/11_Recursos/Cursos"

# ---------- APPS: agrupación y nombres ----------
GROUPS = {
 "Redes y CPD": "CPD-Designer Constructor-Validador-Cables-RJ-45 Constructor-Visual-Rack-Patch-Panel CyberFirewall-Lab NetCAD NetGhostLab-Troubleshooter-Red-Local NetSim-Router-Lab NirvanaLan PacketStones Simulador-Redes-Educativo SubnetLab-IPv4 WiFiPlanner GhostWiFiLab NOC-Monitor-Lab",
 "Sistemas y soporte IT": "ADLab Administrador_dispositivos BootRescueLab CLI-Sandbox Entrenador-FHS-Linux Grep-it HardwareLab LVMLab MailSetupLab OS-Intall-Lab PatchDay PermisosLab PrinterLab RAIDLab RegeditLab ServiceDeskLab Simulador-Auditoria-Licencias-y-Compatibilidad Simulador-de-Politicas-Copias-de-Seguridad Simulador-Particionado-y-Sistemas-de-Archivos SimuladorPresupuestosHardware simulador-interactivo-bios SysAuditLab-Analizador-Auditoria-SMART-Rendimiento VirtLab Laboratorio-Despliegue-Silencioso Generador-Partes-Tecnicos-IT Entrenamiento-Helpdesk-Nivel1 InventarioCMDB CyberAcademySMR OfiWordStudio DRP-Tabletop Curso-Linux",
 "Hacking y CTF": "CODIGO-CAOS CiberEscape FsocietyCTF HackSandbox HIGHWAY-TO-SHELL GhostPentestExam GhostPivotLab GhostProxmark3Studio ReverseShellGenerator PwnBuilder RootTheFlag sqli-Lab Profile2Pass RockYouFinder SpectroHide EmojiByte DTMF_Codec GhostBountyStudio acdc-console KaliGUI NetPhantom GhostLinuxLab Phishing-Homografico HoneyTokenLab",
 "Defensa y forense": "BlueTeamAI Hardening-Checklist LogHunter ThreatWatch TrustWatch PrivacyProbe Simulador-Incidentes-Malware InspectorKit GhostForensicsLab VerificaDoc cyd-cybersec-studio",
 "OSINT": "DorkIntel Fantasma-OSINT ghost-image-locator-web ghost-image-locator WaySearch FakerStudio",
 "Herramientas y creatividad": "ASCII-ART-STUDIO ClearCut GhostArt GhostBurn GhostFlipStudio KeyForgeWeb LanChat Mark2HTMLStudio QrFactory QuizLens ShellLens",
}
NAMES = {
 "Simulador-Auditoria-Licencias-y-Compatibilidad": "Auditoría de licencias",
 "Simulador-de-Politicas-Copias-de-Seguridad": "Políticas de copias de seguridad",
 "Simulador-Particionado-y-Sistemas-de-Archivos": "Particionado y sistemas de archivos",
 "Simulador-Incidentes-Malware": "Incidentes de malware",
 "Simulador-Redes-Educativo": "Simulador de redes",
 "SimuladorPresupuestosHardware": "Presupuestos de hardware",
 "Generador-Partes-Tecnicos-IT": "Partes técnicos IT",
 "Constructor-Validador-Cables-RJ-45": "Constructor de cables RJ-45",
 "Constructor-Visual-Rack-Patch-Panel": "Rack y patch panel",
 "Entrenamiento-Helpdesk-Nivel1": "Helpdesk Nivel 1",
 "Laboratorio-Despliegue-Silencioso": "Despliegue silencioso",
 "NetGhostLab-Troubleshooter-Red-Local": "NetGhost Lab",
 "SysAuditLab-Analizador-Auditoria-SMART-Rendimiento": "SysAudit Lab",
 "simulador-interactivo-bios": "Simulador de BIOS",
 "Entrenador-FHS-Linux": "Entrenador FHS Linux",
 "OS-Intall-Lab": "Instalación de SO",
 "ghost-image-locator-web": "GeoSpecter OSINT",
 "ghost-image-locator": "Ghost Image Locator (código)",
 "Curso-Linux": "Curso de Linux",
 "Administrador_dispositivos": "Administrador de dispositivos",
 "CyberAcademySMR": "CyberAcademy SMR",
 "Phishing-Homografico": "Phishing homográfico",
 "acdc-console": "ACDC Console", "cyd-cybersec-studio": "CYD CyberSec Studio",
}
SKIP = {".github", "GhostArt-Almacen", "ConcursIT", "Curso-RFID-NFC", "QuizLens"}  # ConcursIT va en Juegos; el curso RFID va en Cursos (academia)

def short(d, n=80, name=""):
    d = re.sub(r"\s+", " ", (d or "")).strip()
    # quita el nombre del proyecto al principio: "NetCAD: ...", "GhostWiFi Lab - ..."
    key = re.sub(r"[^a-z0-9]", "", name.lower())
    m = re.match(r"([^:–—-]{2,40}?)\s*[:–—-]\s+(.*)", d)
    if m and (re.sub(r"[^a-z0-9]", "", m.group(1).lower()) in key or key in re.sub(r"[^a-z0-9]", "", m.group(1).lower())):
        d = m.group(2)
    d1 = re.split(r"(?<=[.;])\s", d)[0]
    d2 = re.split(r"(?<=[.;:])\s", d1)[0]
    d = (d2 if len(d2) >= 18 else d1).rstrip(".:;")
    if len(d) > n:
        d = d[:n].rsplit(" ", 1)[0].rstrip(",;:-") + "…"
    return d[:1].upper() + d[1:]

group_of = {r: g for g, names in GROUPS.items() for r in names.split()}
apps, unclassified = [], []
for r in sorted(repos, key=lambda r: r["name"].lower()):
    n = r["name"]
    if n in SKIP: continue
    g = group_of.get(n)
    if not g:
        unclassified.append(n); g = "Otras"
    hp = r["homepageUrl"] or ""
    url = hp if "github.io" in hp else f"{ORG}/{n}"
    title = NAMES.get(n, n.replace("-", " ").replace("_", " ") if len(n) > 24 else n)
    desc = short(r["description"], name=n) + ("" if "github.io" in hp else " · código en GitHub")
    apps.append([title, desc, url, g])
order = list(GROUPS) + ["Otras"]
apps.sort(key=lambda a: (order.index(a[3]), a[0].lower()))
if unclassified: print("SIN CLASIFICAR (van a «Otras»):", unclassified)

# ---------- ACADEMY ----------
academy = [
 ["Portada de la academia", "Toda la formación gratuita, por áreas", ACA + "/", "Empieza aquí"],
 ["01 · Fundamentos", "Guías de hardware, SO, redes, cloud e ITIL", ACA + "/01_fundamentals.html", "Áreas"],
 ["02 · InfoSec", "Conceptos de seguridad de la información", ACA + "/02_infosec.html", "Áreas"],
 ["03 · Flujo de pentest", "Metodología paso a paso", ACA + "/03_pentest_workflow.html", "Áreas"],
 ["04 · Guided Labs", "Laboratorios guiados paso a paso", ACA + "/04_guided-labs.html", "Áreas"],
 ["05 · GhostLabs", "Laboratorios propios", ACA + "/05_ghostlabs.html", "Áreas"],
 ["06 · CTF Labs", "Máquinas y retos para practicar", ACA + "/06_ctf_labs.html", "Áreas"],
 ["07 · Media", "Vídeo y material multimedia", ACA + "/07_media.html", "Áreas"],
 ["08 · Dashboards", "Paneles", ACA + "/08_dashboards.html", "Áreas"],
 ["09 · Toolkit", "Herramientas por categorías", ACA + "/09_toolkit.html", "Áreas"],
 ["10 · Office", "Ofimática", ACA + "/10_office.html", "Áreas"],
 ["11 · Recursos", "Cursos, simuladores, tests de certificación", ACA + "/11_recursos.html", "Áreas"],
 ["12 · Examen", "Evalúa lo aprendido y obtén diploma", ACA + "/12_examen.html", "Áreas"],
]
# ---------- CURSOS ----------
cursos = [
 ["GhostOSINT", "OSINT + GEOSINT, 14 módulos con caso práctico", CUR + "/GhostOSINT/Curso/curso-ghostosint.html", "Cursos de seguridad"],
 ["GhostAD", "Active Directory: pentesting y defensa", CUR + "/GhostAD/Curso/curso-ghostad.html", "Cursos de seguridad"],
 ["GhostOffensive", "Pentesting con laboratorios propios", CUR + "/GhostOffensive/Curso/curso-ghostoffensive.html", "Cursos de seguridad"],
 ["GhostForensics", "Análisis forense, 21 módulos", CUR + "/GhostForensics/Curso/curso-ghostforensics.html", "Cursos de seguridad"],
 ["GhostWiFi", "Wi-Fi y BLE: análisis y defensa", CUR + "/GhostWiFi/Curso/curso-ghostwifi.html", "Cursos de seguridad"],
 ["Bug Bounty", "Metodología con casos reales anonimizados", CUR + "/Curso-BugBounty/index.html", "Cursos de seguridad"],
 ["Manual de Burp Suite", "21 capítulos con capturas reales", CUR + "/BurpSuite/Curso/curso-burp.html", "Cursos de seguridad"],
 ["CYD CyberSec Studio", "Curso teórico-práctico de ciberseguridad", CUR + "/CYD-CyberSec-Studio/curso-cyd.html", "Cursos de seguridad"],
 ["RFID / NFC", "Curso de RFID y NFC", CUR + "/RFID-NFC/curso-rfid.html", "Cursos de seguridad"],
 ["GhostGit", "Git y GitHub con enfoque seguridad", CUR + "/GhostGit/Curso/curso-ghostgit.html", "Sistemas y nube"],
 ["GhostCloud", "Docker, AWS y Azure", CUR + "/GhostCloud/Curso/curso-ghostcloud.html", "Sistemas y nube"],
 ["GhostLinux", "Curso de Linux con laboratorio", CUR + "/GhostLinux/curso-ghostlinux.html", "Sistemas y nube"],
 ["Curso de Linux", "De la terminal a la administración", "https://unfantasmaenelsistema.github.io/Curso-Linux/", "Sistemas y nube"],
 ["GhostFlix", "App vulnerable para practicar con Burp", CUR + "/BurpSuite/BurpLabs/GhostFlix/GhostFlix.html", "Labs vulnerables (Burp)"],
 ["GhostCart", "Tienda online vulnerable", CUR + "/BurpSuite/BurpLabs/GhostCart/GhostCart.html", "Labs vulnerables (Burp)"],
 ["GhostGram", "Red social vulnerable", CUR + "/BurpSuite/BurpLabs/GhostGram/GhostGram.html", "Labs vulnerables (Burp)"],
 ["GhostRace", "Condiciones de carrera", CUR + "/BurpSuite/BurpLabs/GhostRace/GhostRace.html", "Labs vulnerables (Burp)"],
 ["GhostAuth", "Fallos de autenticación", CUR + "/BurpSuite/BurpLabs/GhostAuth/GhostAuth.html", "Labs vulnerables (Burp)"],
 ["Simuladores de seguridad", "OSI, SQLi, XSS, TLS, permisos…", ACA + "/11_recursos.html", "Más recursos"],
 ["Tests de certificación", "CEH, Security+, CISSP, AZ-104, CCNA…", ACA + "/11_recursos.html", "Más recursos"],
]
# ---------- JUEGOS ----------
G = ACA + "/games/"
games = [
 ["Ghost Invaders", "Remake de Space Invaders", G + "ghost-invaders.html", "Arcades Ghost"],
 ["GhostMan", "Remake de Pac-Man", G + "ghostman.html", "Arcades Ghost"],
 ["Ghostroids", "Remake de Asteroids", G + "ghostroids.html", "Arcades Ghost"],
 ["GhostGalaga", "Remake de Galaga", G + "ghostgalaga.html", "Arcades Ghost"],
 ["GhostQbert", "Remake de Q*bert", G + "ghostqbert.html", "Arcades Ghost"],
 ["GhostBomber", "Remake de Bomberman", G + "ghostbomber.html", "Arcades Ghost"],
 ["GhostBreaker", "Rompeladrillos", G + "ghostbreaker.html", "Arcades Ghost"],
 ["GhostWorm", "Remake de Snake", G + "ghostworm.html", "Arcades Ghost"],
 ["Ghost2048", "Remake de 2048", G + "ghost2048.html", "Arcades Ghost"],
 ["GhostSweeper", "Buscaminas", G + "ghostsweeper.html", "Arcades Ghost"],
 ["GhostCrossing", "Cruza sin que te atropellen", G + "ghostcrossing.html", "Arcades Ghost"],
 ["GhostDefense", "Arcade de defensa", G + "ghostdefense.html", "Arcades Ghost"],
 ["GhostKill", "Arcade de acción", G + "ghostkill.html", "Arcades Ghost"],
 ["GhostType", "Mecanografía arcade", G + "ghosttype.html", "Arcades Ghost"],
 ["GhostSOC", "Arcade de analista SOC", G + "ghostsoc.html", "Arcades Ghost"],
 ["GhostBreach", "Escape room SOC", G + "ghostbreach.html", "Arcades Ghost"],
 ["CiberEscape", "Escape room CTF", "https://unfantasmaenelsistema.github.io/CiberEscape/", "Otros juegos"],
 ["FsocietyCTF", "Seis fases de intrusión encadenadas", "https://unfantasmaenelsistema.github.io/FsocietyCTF/", "Otros juegos"],
 ["CyberAcademy SMR", "Aventura point & click de soporte IT", "https://unfantasmaenelsistema.github.io/CyberAcademySMR/", "Otros juegos"],
]

# ---------- TIENDA (store_raw.json se genera con scrape_site.py; sin precios a propósito) ----------
STORE_NAMES = {"ghostwifi":"GhostWiFi","ghostbt":"GhostBT","ghostpdf":"GhostPDF","ghostpolicy":"GhostPolicy","ghostcap":"GhostCap",
 "ghostlog":"GhostLog","ghostram":"GhostRAM","ghostincident":"GhostIncident","ghostapk":"GhostAPK","webghostaudit":"WebGhostAudit",
 "wp-ghost-audit":"WP Ghost Audit","ghosttrace":"GhostTrace","recoverpro":"RecoverPro","winmedic":"WinMedic",
 "windows-health-auditor":"Windows Health Auditor","winbofh":"WinBOFH","ghostdupe":"GhostDupe","ghoststudioweb":"GhostStudioWeb",
 "ghostvoice":"GhostVoice","slideghost":"SlideGhost","ghostmix":"GhostMix","aulashare":"AulaShare"}
STORE_GROUP = {"Seguridad y auditoría":"ghostwifi ghostbt ghostpolicy ghostlog ghostram ghostincident ghostapk webghostaudit wp-ghost-audit ghosttrace",
 "Windows y sistemas":"recoverpro winmedic windows-health-auditor winbofh",
 "Documentos, audio y vídeo":"ghostpdf ghostcap ghostdupe ghoststudioweb ghostvoice slideghost ghostmix aulashare"}
sgroup = {k: g for g, v in STORE_GROUP.items() for k in v.split()}
store = [["Ver toda la tienda", "Catálogo completo de GhoStore", STORE + "/", "Empieza aquí"]]
raw = json.loads((HERE / "store_raw.json").read_text(encoding="utf8"))
for href, text in raw:
    slug = href.strip("/").split("/")[-1]
    if slug not in STORE_NAMES: continue
    name = STORE_NAMES[slug]
    m = re.match(r"\d+\s+" + re.escape(name) + r"\s+(?:Nuevo\s+)?(.*)", text)
    d = m.group(1) if m else ""
    d = re.split(r"(?<=\.)\s", d)[0].rstrip(".")
    if len(d) > 90: d = d[:90].rsplit(" ", 1)[0] + "…"
    store.append([name, d, f"{STORE}/{href}", sgroup.get(slug, "Más")])
store = [store[0]] + sorted(store[1:], key=lambda a: (list(STORE_GROUP).index(a[3]) if a[3] in STORE_GROUP else 9, a[0].lower()))

# ---------- ARTÍCULOS (wp.json: categorías y páginas del WordPress, sin recuentos) ----------
wp = json.loads((HERE / "wp.json").read_text(encoding="utf8"))
pages = {pg["link"].replace(WEB, ""): re.sub("<[^>]+>", "", pg["title"]["rendered"]).replace("&#038;", "&").replace("&amp;", "&") for pg in wp["pages"]}
art = [
 ["Blog", "Todos los artículos", WEB + "/blog/", "Empieza aquí"],
 ["Ghost Hacking Courses", "Cursos de hacking ético gratis", WEB + "/cursos-hacking-etico-gratis/", "Empieza aquí"],
 ["GhostApps", "Las apps de la casa", WEB + "/ghostapps/", "Empieza aquí"],
 ["GhostGames", "Los arcades en una galería", WEB + "/ghostgames/", "Empieza aquí"],
 ["Repositorio de enlaces", "Enlaces revisados por temas", WEB + "/repositorio-de-enlaces/", "Empieza aquí"],
 ["Distroteca", "Enlaces oficiales a distribuciones", WEB + "/distroteca/", "Empieza aquí"],
]
SKIPCAT = {"formacion", "enlaces", "recursos", "uncategorized", "sin-categoria", "formacion-y-entrenamiento"}
for c in wp["cats"]:
    if c["slug"] in SKIPCAT or c["count"] < 6: continue
    art.append([c["name"].replace("&amp;", "&"), "", c["link"], "Temas del blog"])
NOCERT = {"/blog/", "/ghostapps/", "/ghostgames/", "/cursos-hacking-etico-gratis/", "/zona-ctf/", "/repositorio-de-enlaces/", "/distroteca/",
          "/politica-de-privacidad/", "/aviso-legal/", "/politica-de-cookies/", "/contacto/", "/lpic-1-2/"}  # lpic-1-2 duplica a /lpic-1/
art.append(["Test Certificaciones", "Todos los tests de certificación", WEB + "/test-certificaciones/", "Preparación de certificaciones"])
for k, title in sorted(pages.items(), key=lambda kv: kv[1].lower()):
    if k in NOCERT or k == "/test-certificaciones/": continue
    art.append([title, "Test de práctica", WEB + k, "Preparación de certificaciones"])

# ---------- YOUTUBE ----------
YT = "https://www.youtube.com"
yt = [
 ["Canal @Cursos_de_Formacion", "Todo el canal", YT + "/@Cursos_de_Formacion", "Empieza aquí"],
 ["Ciberseguridad sin palabras raras", "Lista de reproducción", YT + "/playlist?list=PL7bWjvwgAPGTxf_1Is90KFBaeYwCnewk_", "Listas de reproducción"],
 ["Arsenal Red Team", "Lista de reproducción", YT + "/playlist?list=PL7bWjvwgAPGQ6CSSvcnRvVfYnPNV6NKCt", "Listas de reproducción"],
 ["Alice y Bob: canal seguro", "Pódcast en episodios", YT + "/playlist?list=PL7bWjvwgAPGQhbgVwr9sBgBWI93sqBa86", "Listas de reproducción"],
 ["404 historias no encontradas", "Historias de la red", YT + "/playlist?list=PL7bWjvwgAPGQmCcyehh7x3Xf2AEm7-7ca", "Listas de reproducción"],
]
# ---------- GITHUB ----------
gh = [
 ["Organización en GitHub", "Todos los repositorios", ORG, "Empieza aquí"],
 ["Perfil de la organización", "Catálogo con enlaces a cada app", ORG, "Empieza aquí"],
 ["NetPhantom", "Generador de escenarios CTF", ORG + "/NetPhantom", "Proyectos con código"],
 ["KaliGUI", "Interfaz gráfica para herramientas de Kali", ORG + "/KaliGUI", "Proyectos con código"],
 ["ACDC Console", "Consola de control y despliegue", ORG + "/acdc-console", "Proyectos con código"],
 ["GhostLinuxLab", "Linux real en el navegador", ORG + "/GhostLinuxLab", "Proyectos con código"],
 ["LanChat", "Chat para tu red local desde la terminal", ORG + "/LanChat", "Proyectos con código"],
 ["GhostArt", "Banco de ilustraciones CC BY 4.0", "https://unfantasmaenelsistema.github.io/GhostArt/", "Para reutilizar"],
]
# ---------- ??? ----------
mas = [
 ["Abrir la consola", "Para curiosos: escribe help (también con la tecla ` o F2)", "#terminal", "Secreto"],
 ["Contacto", "Escríbenos desde la web", WEB + "/contacto/", "Habla con nosotros"],
 ["¿Qué echas en falta?", "Propón una idea, un curso o una app", WEB + "/contacto/", "Habla con nosotros"],
 ["Apoya la academia", "Donativo voluntario (la academia es gratuita)", "https://donate.stripe.com/00w28r4spg2YgLf0Il67S00", "Ayuda al proyecto"],
]

RACKS = [
 dict(id="academy", n="ACADEMY", t="Ghost Academy", s="Aprende gratis", lead="La academia 100% gratuita: guías, laboratorios guiados, CTF, herramientas y recursos.", items=academy),
 dict(id="cursos", n="CURSOS", t="Cursos", s="Rutas completas", lead="Cursos largos con caso práctico, laboratorios y banderas propias.", items=cursos),
 dict(id="apps", n="APPS", t="Apps y laboratorios", s="En el navegador", lead="Simuladores y herramientas abiertas, con licencia libre y en vivo en GitHub Pages.", items=apps),
 dict(id="juegos", n="JUEGOS", t="Juegos", s="Arcades y más", lead="Remakes clásicos con mascota, escape rooms y retos CTF jugables.", items=games),
 dict(id="tienda", n="STORE", t="GhoStore", s="Herramientas de pago", lead="La única parte de pago: utilidades para Windows, seguridad y multimedia.", items=store),
 dict(id="articulos", n="ARTÍCULOS", t="Artículos y guías", s="Blog y enlaces", lead="El blog por temas, las páginas de la casa y la preparación de certificaciones.", items=art),
 dict(id="youtube", n="YOUTUBE", t="Canal de YouTube", s="En vídeo", lead="Cursos, podcast e historias en vídeo.", items=yt),
 dict(id="github", n="GITHUB", t="Org en GitHub", s="Código abierto", lead="Todo el código, abierto. Cada app tiene su repositorio.", items=gh),
 dict(id="x", n="???", t="Próximamente", s="Rack libre", lead="Siempre hay un servidor más por encender. Cuéntanos qué quieres ver.", items=mas),
]

block = "/*DATA-START*/\nconst RACKS=" + json.dumps(RACKS, ensure_ascii=False, separators=(",", ":")) + ";\n/*DATA-END*/"
p = HERE.parent / "index.html"
t = p.read_text(encoding="utf8")
if "/*DATA-START*/" in t:
    t = re.sub(r"/\*DATA-START\*/.*?/\*DATA-END\*/", lambda m: block, t, flags=re.S)
else:
    t = re.sub(r"const RACKS=\[.*?\n\];\n", lambda m: block + "\n", t, count=1, flags=re.S)
p.write_text(t, encoding="utf8")
print("OK", {r["id"]: len(r["items"]) for r in RACKS})
