import json, re, html as H
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
EN=json.load(open(R+'herramientas/en.json',encoding='utf-8'))
def add(es,en): EN[' '.join(es.split())]=en
# segmentos: str par (es,en) o ('a',href,es,en)
def seg(parts):
    out=''
    for s in parts:
        if s[0]=='a':
            _,href,es,en=s; add(es,en)
            ext=href.startswith('http')
            out+=f'<a href="{href}"'+(' rel="noopener"' if ext else '')+f'>{H.escape(es,False)}</a>'
        else:
            es,en=s; add(es,en); out+=H.escape(es,False)
    return out
def P(*parts): return f'          <p>{seg(parts)}</p>\n'
def Q(es,en): add(es,en); return f'          <h3>{H.escape(es,False)}</h3>\n'
def OL(*items): return '          <ol>\n'+''.join(f'            <li>{seg(it)}</li>\n' for it in items)+'          </ol>\n'
def UL(*items): return '          <ul>\n'+''.join(f'            <li>'+(f'<strong>{seg(it[:1])}</strong>{seg(it[1:])}' if it[0][0]!='a' and it[0][0].endswith(': ') else seg(it))+'</li>\n' for it in items)+'          </ul>\n'
def SEC(id,es,en,body):
    add(es,en)
    return f'''      <section class="bloque" aria-labelledby="{id}">
        <h2 id="{id}">{es}</h2>
        <div class="texto faq">
{body}        </div>
      </section>

'''
JF='juegos-favoritos.html'
s1=SEC('titulo-empezar','Empezar a jugar','Getting started',
 Q('¿Se puede jugar a videojuegos sin ver?','Can you play video games without sight?')+
 P(('Sí. Cada vez más juegos traen opciones para personas ciegas o con baja visión: menús que se leen en voz alta, audiodescripción de las escenas, sonidos que avisan de obstáculos, enemigos y objetos, o ayudas para no perderse. Y cuando el juego no las trae, a veces las añade la comunidad con un mod.',
    'Yes. More and more games include options for blind and low-vision players: menus read aloud, audio description of scenes, sounds that warn you about obstacles, enemies and objects, and help so you don’t get lost. And when a game doesn’t have them, the community sometimes adds them with a mod.'))+
 Q('¿Qué necesito para empezar?','What do I need to get started?')+
 P(('Una consola o un ordenador y unos buenos auriculares. Casi toda la información llega por el sonido y, con auriculares, se oye mucho mejor de qué lado viene cada cosa. No hace falta ningún mando especial: se juega con el mando normal.',
    'A console or a computer and a good pair of headphones. Almost all the information comes through sound, and with headphones it’s much easier to tell which side everything is coming from. You don’t need a special controller: you play with the normal one.'))+
 Q('¿Consola, ordenador o móvil?','Console, computer or phone?')+
 UL([('Consola: ','Console: '),('es lo más sencillo para empezar. PlayStation 5, Xbox Series y Nintendo Switch 2 traen su propio lector de pantalla para los menús, y muchos de los juegos más accesibles salen en ellas.','the easiest way to start. PlayStation 5, Xbox Series and Nintendo Switch 2 have their own screen reader for the menus, and many of the most accessible games come out on them.')],
    [('Ordenador: ','Computer: '),('hay más juegos y es donde funcionan casi todos los mods. Se juega con el lector de pantalla de siempre: NVDA, JAWS o el Narrador de Windows.','there are more games, and it’s where almost all mods work. You play with your usual screen reader: NVDA, JAWS or Windows Narrator.')],
    [('Móvil: ','Phone: '),('con VoiceOver (iPhone) o TalkBack (Android) se pueden jugar muchos juegos sencillos y audiojuegos.','with VoiceOver (iPhone) or TalkBack (Android) you can play lots of simple games and audio games.')])+
 Q('¿Cómo activo el lector de pantalla de la consola?','How do I turn on the console’s screen reader?')+
 UL([('Xbox: ','Xbox: '),('en Configuración, Accesibilidad, Narrador. También se puede encender y apagar manteniendo pulsado el botón Xbox hasta que el mando vibre y pulsando después el botón Menú.','go to Settings, Accessibility, Narrator. You can also turn it on and off by holding the Xbox button until the controller vibrates and then pressing the Menu button.')],
    [('PlayStation 5: ','PlayStation 5: '),('en Ajustes, Accesibilidad, Lector de pantalla. En ese mismo apartado se puede configurar un atajo para activarlo pulsando tres veces el botón PS.','go to Settings, Accessibility, Screen Reader. In the same section you can set up a shortcut to turn it on by pressing the PS button three times.')],
    [('Nintendo Switch 2: ','Nintendo Switch 2: '),('en Configuración de la consola, Accesibilidad. Con la consola actualizada, también se puede activar desde el primer encendido manteniendo pulsado el botón Y, sin ayuda de nadie. La primera Nintendo Switch no tiene lector de pantalla.','go to System Settings, Accessibility. With the system updated, you can also turn it on from the very first start-up by holding the Y button, with no help from anyone. The original Nintendo Switch has no screen reader.')])+
 P(('La primera vez puede venir bien que alguien que vea te ayude a llegar hasta ahí.','The first time, it can help to have a sighted person get you there.'))+
 Q('¿Y cuando abro el juego?','And when I open the game?')+
 P(('Muchos juegos preguntan por la accesibilidad nada más empezar, o leen el primer menú en voz alta. Si no, busca en las opciones un apartado llamado Accesibilidad. Algunos, como ','Many games ask about accessibility as soon as you start, or read the first menu aloud. If not, look in the options for a section called Accessibility. Some, like '),
   ('a',JF+'#the-last-of-us-2','The Last of Us Parte II','The Last of Us Part II'),
   (', tienen un ajuste que lo activa todo de golpe para jugadores ciegos. Activa el narrador de menús, la audiodescripción si la hay y las señales de sonido.',', have a setting that turns everything on at once for blind players. Turn on the menu narration, audio description if there is any, and the sound cues.'))+
 Q('¿Con qué juego empiezo?','Which game should I start with?')+
 P(('Depende de lo que te guste. Algunas ideas de nuestra lista:','It depends on what you like. Some ideas from our list:'))+
 UL([('Si te gustan las historias: ','If you like stories: '),('a',JF+'#as-dusk-falls','As Dusk Falls','As Dusk Falls'),(', una película interactiva en la que vas tomando decisiones.',', an interactive film where you make the decisions.')],
    [('Para pelear: ','For fighting: '),('a',JF+'#mortal-kombat-1','Mortal Kombat 1','Mortal Kombat 1'),(' o ',' or '),('a',JF+'#street-fighter-6','Street Fighter 6','Street Fighter 6'),('.','.')],
    [('Para conducir: ','For driving: '),('a',JF+'#forza-motorsport','Forza Motorsport','Forza Motorsport'),('.','.')],
    [('Para una gran aventura: ','For a big adventure: '),('a',JF+'#the-last-of-us-2','The Last of Us Parte II','The Last of Us Part II'),('.','.')])+
 P(('En ','In '),('a',JF,'Juegos favoritos','Favourite games'),(' puedes filtrar por plataforma, por opciones de accesibilidad y por si está doblado al castellano.',' you can filter by platform, by accessibility options and by whether it has Spanish voices.'))+
 Q('¿Es normal perderse al principio?','Is it normal to get lost at first?')+
 P(('Totalmente. Los primeros ratos son para aprender a orientarse por el sonido. Baja la dificultad, activa todas las ayudas sin complejos y date tiempo: se coge el truco antes de lo que parece.','Totally. The first sessions are for learning to find your way by sound. Lower the difficulty, turn on every assist without a second thought and give yourself time: you get the hang of it sooner than you’d think.')))

s2=SEC('titulo-mods','Mods','Mods',
 Q('¿Qué es un mod?','What is a mod?')+
 P(('Un mod (de «modificación») es un añadido para un juego que no hace el estudio, sino aficionados. Hay mods de todo tipo, y los de accesibilidad hacen cosas como enviar los textos y menús del juego a tu lector de pantalla, añadir sonidos para orientarte o describir lo que pasa. Gracias a ellos se pueden jugar sin ver juegos que nacieron sin accesibilidad, como ',
    'A mod (short for “modification”) is an add-on for a game made not by the studio but by fans. There are mods of every kind, and accessibility mods do things like sending the game’s text and menus to your screen reader, adding sounds to help you find your way, or describing what is happening. Thanks to them, you can play games that were never designed to be accessible without sight, such as '),
   ('a',JF+'#final-fantasy-vii','Final Fantasy VII','Final Fantasy VII'),(' o ',' or '),('a',JF+'#ace-attorney','Phoenix Wright: Ace Attorney Trilogy','Phoenix Wright: Ace Attorney Trilogy'),('.','.'))+
 Q('¿Se pueden usar en consola?','Can I use them on a console?')+
 P(('Casi nunca. Los mods de accesibilidad son, casi siempre, para la versión de ordenador del juego.','Almost never. Accessibility mods are almost always for the computer version of the game.'))+
 Q('¿Dónde los encuentro?','Where can I find them?')+
 P(('En la ','In the '),('a','https://blindgaming.net/','Blind Gaming Database','Blind Gaming Database'),
   (', que recoge cientos de juegos y mods accesibles, y en el foro de ',', which lists hundreds of accessible games and mods, and on the '),('a','https://forum.audiogames.net/','AudioGames.net','AudioGames.net'),
   ('. Descárgalos siempre de la página de su autor (muchas veces está en GitHub) y no de webs de descargas que no conozcas.',' forum. Always download them from the author’s own page (often on GitHub), never from download sites you don’t know.'))+
 Q('¿Cómo se instala un mod?','How do I install a mod?')+
 P(('Cada mod se instala a su manera, pero casi todos siguen estos pasos:','Every mod is installed a little differently, but almost all follow these steps:'))+
 OL([('Compra e instala el juego en el ordenador (por ejemplo, en Steam) y comprueba qué versión del juego necesita el mod.','Buy and install the game on your computer (on Steam, for example) and check which version of the game the mod needs.')],
    [('Descarga el mod desde la página de su autor.','Download the mod from the author’s page.')],
    [('Abre el archivo de instrucciones que lo acompaña, que suele llamarse «Léeme» o «Readme». Ahí explica exactamente qué hacer.','Open the instructions file that comes with it, usually called “Readme”. It explains exactly what to do.')],
    [('Descomprime el mod y copia sus archivos en la carpeta donde está instalado el juego. En Steam, la encuentras en la Biblioteca: abre el menú contextual del juego y elige Administrar, Ver archivos locales.','Unzip the mod and copy its files into the folder where the game is installed. On Steam, you’ll find it in your Library: open the game’s context menu and choose Manage, Browse local files.')],
    [('Algunos mods necesitan instalar antes un programa que los carga, como BepInEx o MelonLoader. Si es así, las instrucciones lo dicen.','Some mods need a loader program installed first, such as BepInEx or MelonLoader. If so, the instructions will say.')],
    [('Abre tu lector de pantalla y arranca el juego. Si no habla, revisa que el lector esté abierto y que la versión del juego sea la correcta.','Start your screen reader and launch the game. If it doesn’t speak, check that the screen reader is running and that you have the right version of the game.')])+
 Q('¿Es seguro? ¿Es legal?','Is it safe? Is it legal?')+
 P(('Usar un mod en un juego que has comprado, para jugar tú solo, es algo muy habitual. Eso sí: no los uses en partidas en línea contra otros jugadores, porque te podrían expulsar. Descárgalos solo de sitios de confianza; a veces el antivirus avisa de un mod que en realidad es inofensivo, y por eso conviene saber de dónde viene. Y antes de instalarlo, haz una copia de tus partidas guardadas.',
    'Using a mod in a game you’ve bought, to play on your own, is very common. But don’t use them in online matches against other players, as you could get banned. Only download them from trusted sites; sometimes your antivirus flags a mod that is actually harmless, which is why you should know where it comes from. And before installing one, back up your saved games.'))+
 Q('¿Cómo lo quito?','How do I remove it?')+
 P(('Borra los archivos que copiaste. En Steam también puedes usar la opción de verificar la integridad de los archivos del juego, que devuelve a su estado original los archivos que el mod había cambiado; los que añadió puede que tengas que borrarlos a mano.',
    'Delete the files you copied. On Steam you can also use the option to verify the integrity of the game files, which restores any files the mod changed; files it added you may have to delete by hand.')))

s3=SEC('titulo-otras','Otras dudas','Other questions',
 Q('¿Qué es un audiojuego?','What is an audio game?')+
 P(('Un juego hecho solo con sonido, sin imagen o casi sin ella, pensado desde el principio para jugarse sin ver. Hay muchísimos, muchos gratis, y en ','A game made only with sound, with no picture or almost none, designed from the start to be played without sight. There are loads of them, many free, and '),('a','https://www.audiogames.net/','AudioGames.net','AudioGames.net'),(' hay una gran colección.',' has a big collection.'))+
 Q('¿Puedo jugar con alguien que ve?','Can I play with a sighted person?')+
 P(('Claro. Además de los juegos cooperativos, Xbox tiene el modo Copiloto, que hace que dos mandos funcionen como uno: así alguien te puede echar una mano en un momento difícil sin quitarte el mando. PlayStation 5 tiene una opción parecida.',
    'Of course. As well as co-op games, Xbox has Copilot, which makes two controllers work as one: someone can help you through a tricky moment without taking your controller. PlayStation 5 has a similar option.'))+
 Q('¿Cómo sé si un juego es accesible antes de comprarlo?','How do I know if a game is accessible before buying it?')+
 P(('Mira la ','Check the '),('a','https://blindgaming.net/','Blind Gaming Database','Blind Gaming Database'),(', las reseñas de accesibilidad de ',', the accessibility reviews on '),('a','https://caniplaythat.com/','Can I Play That?','Can I Play That?'),
   (' y lo que cuentan otros jugadores ciegos en redes y en YouTube. La tienda de Xbox también indica qué opciones de accesibilidad tiene cada juego. Y, por supuesto, nuestros ',' and what other blind players say on social media and YouTube. The Xbox store also lists each game’s accessibility features. And, of course, our '),('a',JF,'juegos favoritos','favourite games'),('.','.'))+
 Q('Un juego que me gusta no es accesible. ¿Qué hago?','A game I like isn’t accessible. What can I do?')+
 P(('Díselo al estudio por sus redes o por su soporte: cuantas más personas lo piden, más caso hacen. Y si eres tú quien está haciendo el juego, ','Tell the studio, on social media or through their support: the more people ask, the more they listen. And if you’re the one making the game, '),('a','asesoramiento.html','te ayudamos','we can help'),('.','.'))+
 Q('¿Tienes otra pregunta?','Got another question?')+
 P(('Escríbenos en X: ','Write to us on X: '),('a','https://x.com/videociegos','@videociegos','@videociegos'),('.','.')))

head=open(R+'asesoramiento.html',encoding='utf-8').read()
top=head[:head.index('  <main id="contenido">')].replace('\n          <li><a href="preguntas-frecuentes.html">Preguntas frecuentes</a></li>','')
D_ES='Cómo empezar a jugar sin ver, qué es un mod y cómo se instala, y otras dudas sobre videojuegos accesibles.'
D_EN='How to start playing without sight, what a mod is and how to install one, and other questions about accessible games.'
add(D_ES,D_EN); add('Preguntas frecuentes · Videociegos','FAQ · Videociegos'); add('Preguntas frecuentes','FAQ')
SUB_ES='Cómo empezar a jugar sin ver, qué es un mod, cómo se instala y otras dudas que nos llegan a menudo.'
add(SUB_ES,'How to start playing without sight, what a mod is, how to install one and other questions we often get.')
top=top.replace('Asesoramiento · Videociegos','Preguntas frecuentes · Videociegos')
top=re.sub(r'content="Asesoramiento de accesibilidad[^"]*"',f'content="{D_ES}"',top)
top=top.replace('asesoramiento.html','preguntas-frecuentes.html')
top=top.replace('<li><a href="preguntas-frecuentes.html" aria-current="page">Asesoramiento</a></li>','<li><a href="asesoramiento.html">Asesoramiento</a></li>\n          <li><a href="preguntas-frecuentes.html" aria-current="page">Preguntas frecuentes</a></li>')
top=re.sub(r'<h1>Asesoramiento</h1>\s*<p>[^<]*</p>',f'<h1>Preguntas frecuentes</h1>\n      <p>{SUB_ES}</p>',top)
tail=head[head.index('  <footer'):] if '  <footer' in head else None
assert tail
tail=re.sub(r'<script>(?!.*src).*?</script>\s*','',tail,flags=re.S) if '<script>' in tail else tail
page=top+'  <main id="contenido">\n    <div class="contenedor">\n'+s1+s2+s3+'    </div>\n  </main>\n\n'+tail
open(R+'preguntas-frecuentes.html','w',encoding='utf-8').write(page)
json.dump(EN,open(R+'herramientas/en.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
print('ok')
