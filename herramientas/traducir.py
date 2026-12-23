"""Genera la versión en inglés de la web (carpeta en/) a partir de las páginas en español
y de las traducciones de herramientas/en.json. Uso: python3 herramientas/traducir.py
Los textos que no están en en.json (por ejemplo, titulares de prensa) se quedan en español."""
import json, re, os
from bs4 import BeautifulSoup, Comment

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://mrtcontreras.github.io/videociegos/"
PAGINAS = ['index.html','articulos.html','medios.html','eventos.html','colaboraciones.html',
           'juegos-favoritos.html','videociegoty.html','asesoramiento.html','fotos.html','gracias.html','preguntas-frecuentes.html']
T = json.load(open(os.path.join(RAIZ,'herramientas','en.json'), encoding='utf-8'))
ATTRS = ['alt','aria-label','placeholder','title']
norm = lambda s: ' '.join(s.split())

def tr(s):
    n = norm(s)
    if n in T:
        ini = s[:len(s)-len(s.lstrip())]; fin = s[len(s.rstrip()):]
        return ini + T[n] + fin
    return None

def es_recurso(v):
    return v and not re.match(r'^(https?:|mailto:|tel:|#|/|data:|\.\./)', v) and not re.match(r'^[\w-]+\.html(#.*)?$', v)

os.makedirs(os.path.join(RAIZ,'en'), exist_ok=True)
for p in PAGINAS:
    html = open(os.path.join(RAIZ,p), encoding='utf-8').read()
    soup = BeautifulSoup(html, 'html.parser')
    soup.html['lang'] = 'en'
    ES = re.compile(r'[áéíóúñ¿¡]|\b(de|la|el|que|los|las|para|con|del|una|y)\b', re.I)
    for t in soup.find_all(string=True):
        if isinstance(t, Comment) or t.parent.name in ('script','style'): continue
        r = tr(str(t))
        if r is not None: t.replace_with(r)
        elif ES.search(str(t)) and t.parent.name not in ('html','head','title','body','main','section','div','ul','ol'):
            # Texto que se queda en español (titulares de prensa): se marca para que el lector lo lea con voz española
            t.parent['lang'] = 'es'
    for tag in soup.find_all(True):
        for a in ATTRS:
            if tag.has_attr(a):
                r = tr(str(tag[a]))
                if r is not None: tag[a] = r.strip()
        if tag.name == 'meta' and tag.get('content'):
            if tag.get('name') == 'description' or tag.get('property') in ('og:title','og:description','og:image:alt'):
                r = tr(tag['content'])
                if r is not None: tag['content'] = r.strip()
            if tag.get('property') == 'og:locale': tag['content'] = 'en_GB'
            if tag.get('property') == 'og:url': tag['content'] = BASE + 'en/' + ('' if p=='index.html' else p)
        for a in ('href','src'):
            v = tag.get(a)
            if tag.name == 'link' and tag.get('rel') and 'canonical' in tag['rel']:
                tag['href'] = BASE + 'en/' + ('' if p=='index.html' else p); continue
            if tag.name == 'link' and tag.get('rel') and 'alternate' in tag['rel']: continue
            if v and es_recurso(v): tag[a] = '../' + v
            elif v and v.startswith('top10.html'): tag[a] = v.replace('top10.html','juegos-favoritos.html')
    # selector de idioma
    sel = soup.find('a', class_='cambio-idioma')
    if sel:
        sel['href'] = '../' + p; sel['lang'] = 'es'; sel['hreflang'] = 'es'; sel.string = 'Español'
    out = str(soup)
    if p == 'asesoramiento.html':
        for a, b in [('"Enviando…"','"Sending…"'), ('"Nombre: "','"Name: "'), ('"\\nCorreo: "','"\\nEmail: "'),
                     ('"\\nEstudio o empresa: "','"\\nStudio or company: "'), ('"\\nJuego o proyecto: "','"\\nGame or project: "'),
                     ('var asunto = "Nueva consulta de asesoramiento desde la web de Videociegos";','var asunto = "New accessibility consulting enquiry from the Videociegos website";'),
                     ('from_name: "Web de Videociegos"','from_name: "Videociegos website (English)"')]:
            out = out.replace(a, b)
    open(os.path.join(RAIZ,'en',p), 'w', encoding='utf-8').write(out)
print('ok', len(PAGINAS))
