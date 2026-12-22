"""Ikony zamiast emoji: mały font „ZunIk” wbudowany w każdą stronę.

Uruchomienie (z folderu strony, na końcu, po pasek.py, seo.py i zaplecze.py):
    python3 skrypty/ikony.py

Co robi (można puszczać wielokrotnie):
1. zamienia emoji z listy ZAMIANA na znaki fontu ikon (ikony.woff2, nazwy znaków w ikony.json),
2. dopisuje ZunIk do każdego stosu fontów z 'Atkinson Hyperlegible' i 'Bricolage Grotesque',
3. wstawia font w <head> jako <style id="zun-ikony">,
4. wstawia ikonę karty przeglądarki (kot: favicon.ico, img/ikona.svg, img/ikona-180.png).

Wyjątek: łańcuchy pokarmowe. Tam emoji to organizmy w sieciach, więc zostają,
a ikonami są tylko przyciski (znak tuż przed tekstem z tłumaczenia: ${t(...)}).

Ikony: Tabler Icons (MIT, https://tabler.io/icons); żaba i bakteria są własne.
"""
import base64, json, pathlib, re

here = pathlib.Path(__file__).resolve().parent
root = here.parent
CP = {k: chr(v) for k, v in json.loads((here / 'ikony.json').read_text()).items()}
FONT = ('<style id="zun-ikony">@font-face{font-family:ZunIk;font-weight:100 900;src:url(data:font/woff2;base64,'
        + base64.b64encode((here / 'ikony.woff2').read_bytes()).decode() + ') format("woff2")}</style>')

def favicon(rel):
    # 404 pokazuje się pod dowolnym adresem, więc musi mieć ścieżki od głównego katalogu
    b = '/' if rel == '404.html' else '../' * rel.count('/')
    return (f'<!--favicon--><link rel="icon" href="{b}favicon.ico" sizes="32x32"><link rel="icon" href="{b}img/ikona.svg" type="image/svg+xml">'
            f'<link rel="apple-touch-icon" href="{b}img/ikona-180.png"><!--/favicon-->')


ZAMIANA = {
    '🎲': 'dice-5', '✅': 'circle-check', '❌': 'circle-x', '⏸': 'player-pause', '▶': 'player-play', '⏭': 'player-track-next',
    '⏩': 'player-track-next', '🐞': 'bug', '✨': 'sparkles', '🤔': 'help-circle', '💊': 'pill', '💉': 'vaccine', '🌿': 'leaf',
    '📜': 'book', '🧫': 'microscope', '🔗': 'link', '⚗': 'flask', '🔬': 'microscope', '🥔': 'bubble', '🧪': 'test-pipe',
    '🌱': 'seedling', '🎈': 'balloon', '💡': 'bulb', '🍞': 'bread', '🏃': 'run', '🌳': 'tree', '🦌': 'deer', '🐦': 'feather',
    '🐸': 'zaba', '🌼': 'flower', '🌷': 'plant-2', '🌸': 'trees', '🪴': 'plant', '🦠': 'bakteria', '🍄': 'mushroom', '🦊': 'paw',
    '🐾': 'paw', '⚠': 'alert-triangle', '🌙': 'moon', '☀': 'sun', '🌅': 'sunrise', '🌍': 'world', '🌋': 'volcano',
    '🏞': 'droplets', '🧊': 'mountain', '❄': 'snowflake', '🌊': 'ripple', '💨': 'wind', '🌌': 'galaxy', '🕸': 'topology-star-3',
    '🔭': 'telescope', '🌐': 'world-latitude', '💥': 'atom', '⭐': 'star', '🪐': 'planet', '🪨': 'hexagon', '☄': 'comet',
    '🌠': 'meteor', '📏': 'ruler-2', '🏆': 'trophy', '🔍': 'search', '🧰': 'tools', '🎮': 'device-gamepad-2', '💬': 'message-circle',
    '🗺': 'map-2', '🔎': 'zoom-question', '🚪': 'door', '🔧': 'tools', '🧳': 'luggage', '⏱': 'stopwatch', '📌': 'pin',
    '🔀': 'arrows-shuffle', '📥': 'download', '🃏': 'cards', '📊': 'chart-bar', '♥': 'heart-filled', '♡': 'heart', '⚡': 'bolt', '☠': 'skull',
}
WYJATKI = {'geografia/uklad-sloneczny.html': {'🥔': 'circle-dot'}}
EMO = re.compile('(' + '|'.join(ZAMIANA) + ')\uFE0F?')
RESZTA = re.compile('[\U0001F000-\U0001FAFF\u231A\u231B\u23E9-\u23F3\u2614\u2615\u26A1\u2705\u274C\u2728\u2B50]')

if __name__ == '__main__':
    for f in sorted(root.rglob('*.html')):
        rel = f.relative_to(root).as_posix()
        if rel.startswith('google'):
            continue
        s = old = f.read_text(encoding='utf-8')
        mapa = {**ZAMIANA, **WYJATKI.get(rel, {})}
        zam = lambda m: CP[mapa[m.group(1)]]
        if rel == 'biologia/lancuchy-pokarmowe.html':
            s = re.sub(EMO.pattern + r'(?= \$\{t\()', zam, s)
            s = s.replace('🐞', CP['bug'])
        else:
            s = EMO.sub(zam, s)
        s = s.replace('✔', '✓')
        s = re.sub(r"('(?:Atkinson Hyperlegible|Bricolage Grotesque)')(,(?!ZunIk))", r'\1,ZunIk\2', s)
        s = re.sub(r'<style id="zun-ikony">.*?</style>', '', s, flags=re.S)
        s = re.sub(r'(<head[^>]*>)', lambda m: m.group(1) + FONT, s, count=1)
        s = re.sub(r'<!--favicon-->.*?<!--/favicon-->', '', s, flags=re.S)
        s = s.replace('</title>', '</title>' + favicon(rel), 1)
        if s != old:
            f.write_text(s, encoding='utf-8')
        r = '' if 'lancuchy' in rel else ''.join(sorted(set(RESZTA.findall(s))))
        print('ok', rel, ('ZOSTAŁO: ' + r) if r else '')
