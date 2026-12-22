"""Ukryty „Pokój nauczycielski” (zaplecze/): hasło i lista narzędzi.

Narzędzia to zwykłe pliki *.html w folderze zaplecze/ (poza index.html).
Nazwa kafelka to <title>, ikonę i opis można podać w <head>:
    <meta name="zaplecze-ikona" content="🎲">
    <meta name="zaplecze-opis" content="Losuje ucznia do odpowiedzi">

Uruchomienie (z folderu strony):
    python3 skrypty/zaplecze.py           – odświeża listę po dodaniu/zmianie narzędzia
    python3 skrypty/zaplecze.py --haslo   – to samo + ustawia nowe hasło (pyta dwa razy)

Do każdego narzędzia skrypt dokleja w <head> „strażnika”: bez zalogowania strona
przekierowuje na logowanie, a wyszukiwarki jej nie indeksują. To ochrona przed
ciekawskimi, nie przed hakerem (repozytorium jest publiczne).
Do testów hasło można podać w zmiennej środowiskowej ZAPLECZE_HASLO.
"""
import getpass, hashlib, html, json, os, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
d = root / 'zaplecze'
idx = d / 'index.html'

GUARD = ('<!--straz--><meta name="robots" content="noindex, nofollow"><script>try{'
         'if(location.protocol!=="file:"&&!(sessionStorage.getItem("zunZaplecze")||localStorage.getItem("zunZaplecze")))'
         'location.replace("index.html#"+location.pathname.split("/").pop().replace(/\\.html$/,""))}catch(e){}</script><!--/straz-->')
GUARD_RE = re.compile(r'<!--straz-->.*?<!--/straz-->', re.S)

def meta(s, name):
    m = re.search(r'<meta\s+name="%s"\s+content="([^"]*)"' % name, s, re.I)
    return html.unescape(m.group(1)) if m else ''

s = idx.read_text(encoding='utf-8')

if '--haslo' in sys.argv:
    pw = os.environ.get('ZAPLECZE_HASLO')
    if not pw:
        pw = getpass.getpass('Nowe hasło: ')
        if getpass.getpass('Powtórz hasło: ') != pw:
            sys.exit('Hasła się różnią, nic nie zmieniono.')
    if not pw:
        sys.exit('Puste hasło, nic nie zmieniono.')
    h = hashlib.sha256(('zun-zaplecze:' + pw).encode('utf-8')).hexdigest()
    s = re.sub(r"/\*haslo\*/.*?/\*/haslo\*/", "/*haslo*/'%s'/*/haslo*/" % h, s, flags=re.S)
    print('Hasło ustawione.')

tools = []
for f in sorted(d.glob('*.html')):
    if f.name == 'index.html':
        continue
    t = f.read_text(encoding='utf-8')
    t = GUARD_RE.sub('', t)
    t = re.sub(r'(<head[^>]*>)', lambda m: m.group(1) + GUARD, t, count=1)
    f.write_text(t, encoding='utf-8')
    ti = re.search(r'<title>(.*?)</title>', t, re.S | re.I)
    tools.append({'id': f.stem,
                  'nazwa': html.unescape(ti.group(1).strip()) if ti else f.stem,
                  'ikona': meta(t, 'zaplecze-ikona') or '🧰',
                  'opis': meta(t, 'zaplecze-opis')})

lista = json.dumps(tools, ensure_ascii=False).replace('</', '<\\/')
s = re.sub(r'/\*lista\*/.*?/\*/lista\*/', lambda m: '/*lista*/' + lista + '/*/lista*/', s, flags=re.S)
idx.write_text(s, encoding='utf-8')

print(f'Narzędzia w zapleczu: {len(tools)}')
for t in tools:
    print(' ', t['ikona'], t['nazwa'], f'(zaplecze/{t["id"]}.html)')
if "/*haslo*/''" in s:
    print('Uwaga: hasło nie jest ustawione – uruchom z opcją --haslo.')
