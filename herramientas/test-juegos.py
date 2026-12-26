import json, os, re, html as H
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
T = json.load(open(R + 'herramientas/en.json', encoding='utf-8'))
def add(es, en): T[' '.join(es.split())] = en; return H.escape(es, False)
def grupo(nombre, leyenda, opciones, tipo='checkbox', ayuda=None):
    out = f'          <fieldset>\n            <legend>{add(*leyenda)}</legend>\n'
    if ayuda: out += f'            <p class="ayuda-test">{add(*ayuda)}</p>\n'
    for i, (valor, es, en) in enumerate(opciones):
        marc = ' checked' if tipo == 'radio' and i == 0 else ''
        out += f'            <label><input type="{tipo}" name="{nombre}" value="{valor}"{marc}> {add(es, en)}</label>\n'
    return out + '          </fieldset>\n'
cuerpo = '''      <section class="bloque" aria-labelledby="titulo-preguntas">
        <h2 id="titulo-preguntas">''' + add('Cinco preguntas', 'Five questions') + '''</h2>
        <form id="form-test" class="filtros formulario-test">
''' + grupo('tema', ('1. ¿Qué te apetece?', '1. What are you in the mood for?'), [
    ('historia', 'Historias y decisiones', 'Stories and choices'), ('accion', 'Acción y aventura', 'Action and adventure'),
    ('lucha', 'Lucha', 'Fighting'), ('conduccion', 'Conducción', 'Driving'), ('rol', 'Rol', 'Role-playing'),
    ('estrategia', 'Estrategia y construcción', 'Strategy and building'), ('cartas', 'Cartas', 'Cards'),
    ('terror', 'Terror', 'Horror'), ('misterio', 'Misterio e investigación', 'Mystery and investigation'),
    ('musica', 'Música', 'Music'), ('tranquilo', 'Algo tranquilo, sin prisas', 'Something relaxed, at your own pace')],
    ayuda=('Puedes marcar varias. Si no marcas ninguna, valen todas.', 'You can tick several. If you tick none, any will do.')) + \
grupo('plat', ('2. ¿Dónde vas a jugar?', '2. Where will you play?'), [
    ('ps', 'PlayStation', 'PlayStation'), ('xbox', 'Xbox', 'Xbox'), ('switch', 'Nintendo Switch', 'Nintendo Switch'),
    ('pc', 'Ordenador', 'Computer'), ('movil', 'Móvil', 'Phone')],
    ayuda=('Marca todas las que tengas. Si no marcas ninguna, valen todas.', 'Tick all the ones you have. If you tick none, any will do.')) + \
grupo('acc', ('3. ¿Qué necesitas sí o sí?', '3. What do you absolutely need?'), [
    ('narrador', 'Que lea los menús y los textos', 'Menus and text read aloud'),
    ('ad', 'Audiodescripción de las escenas', 'Audio description of scenes'),
    ('navegacion', 'Ayuda para moverme y no perderme', 'Help moving around and not getting lost'),
    ('sonidos', 'Sonidos que avisan de lo que hay alrededor', 'Sounds that tell me what is around')],
    ayuda=('Solo se recomendarán juegos que tengan todo lo que marques.', 'Only games that have everything you tick will be recommended.')) + \
grupo('mods', ('4. ¿Te importa instalar un mod en el ordenador?', '4. Do you mind installing a mod on a computer?'), [
    ('si', 'No me importa, valen juegos con mod', 'I don’t mind, games with mods are fine'),
    ('no', 'Prefiero que la accesibilidad venga en el juego', 'I’d rather the accessibility be built into the game')], tipo='radio') + \
grupo('castellano', ('5. Idioma', '5. Language'), [
    ('si', 'Solo juegos con voces en castellano', 'Only games with Spanish (Spain) voices')]) + \
'          <button type="submit" class="boton">' + add('Ver mis juegos', 'Show my games') + '''</button>
        </form>
      </section>

      <section id="resultado-test" class="bloque resultado-test" aria-labelledby="titulo-resultado" hidden></section>
'''
head = open(R + 'contacto.html', encoding='utf-8').read()
top = head[:head.index('  <main id="contenido">')]
D_ES = 'Test para encontrar videojuegos accesibles para personas ciegas según lo que te apetece y las opciones de accesibilidad que necesitas.'
add(D_ES, 'A quiz to find accessible video games for blind players based on what you feel like and the accessibility features you need.')
SUB = add('Responde a cinco preguntas y te decimos qué juegos de nuestra lista encajan contigo.', 'Answer five questions and we’ll tell you which games from our list suit you.')
add('Test de juegos', 'Game quiz'); add('Test de juegos · Videociegos', 'Game quiz · Videociegos')
top = top.replace('Contacto · Videociegos', 'Test de juegos · Videociegos')
top = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*"', lambda m: m.group(1) + D_ES + '"', top)
top = top.replace('contacto.html', 'test-juegos.html')
top = top.replace('<li><a href="test-juegos.html" aria-current="page">Contacto</a></li>', '<li><a href="contacto.html">Contacto</a></li>')
top = top.replace('<li><a href="juegos-recomendados.html">Juegos recomendados</a></li>', '<li><a href="juegos-recomendados.html">Juegos recomendados</a></li>')
top = re.sub(r'<h1>Contacto</h1>\s*<p>[^<]*</p>', '<h1>Test de juegos</h1>\n      <p>' + SUB + '</p>', top)
tail = head[head.index('  <footer'):]
tail = re.sub(r'<script>(?!.*src).*?</script>\s*', '', tail, flags=re.S)
tail = tail.replace('</body>', '  <script src="test.js" defer></script>\n</body>')
open(R + 'test-juegos.html', 'w', encoding='utf-8').write(top + '  <main id="contenido">\n    <div class="contenedor">\n' + cuerpo + '    </div>\n  </main>\n\n' + tail)
json.dump(T, open(R + 'herramientas/en.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('ok')
