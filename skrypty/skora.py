#!/usr/bin/env python3
"""Wspólny wygląd narzędzi („skóra”) pasujący do strony głównej „Nie wiem,”.

Uruchomienie (z folderu strony): python3 skrypty/skora.py
Zdjęcie skóry:                   python3 skrypty/skora.py --zdejmij

Do każdego narzędzia dokłada: ciemną górę z linkiem powrotnym i ikoną z kafelka,
wspólną paletę (jasną i ciemną), proste rogi oraz kolor przedmiotu.
Puszczaj go na samym końcu: pasek.py, seo.py, zaplecze.py, ikony.py, skora.py.
Własne style narzędzia zostają nietknięte, więc skrypt można puszczać wielokrotnie.
Skóra działa tylko na ekranie: wydruki i pliki Word wyglądają jak dawniej.
Nowe narzędzie: narysuj ikonę w IKONY na stronie głównej, dopisz ją do IKONA (bez wpisu góra będzie bez ikony)
i uruchom skrypt. Po zmianie rysunku na stronie głównej też wystarczy uruchomić skrypt.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
# plik: ikona w górze strony. Rysunki są w jednym miejscu: w liście IKONY na stronie głównej (index.html)
IKONA = {
    'geografia/kazda-mapa-klamie': 'odwzorowania', 'geografia/wspolrzedne-geograficzne': 'wspolrzedne', 'geografia/kalkulator-skali-i-czasu': 'skala',
    'geografia/dane-o-panstwach': 'panstwa', 'geografia/demografia': 'demografia', 'geografia/generator-map-konturowych': 'kontury',
    'geografia/europa-polityczna': 'europa', 'geografia/poziomice': 'poziomice', 'geografia/plyty-litosfery': 'plyty',
    'geografia/rzezba-terenu': 'rzezba', 'geografia/mineraly-i-skaly': 'mineraly', 'geografia/klimatogramy': 'klimat',
    'geografia/mapa-pogody': 'pogoda', 'geografia/ruchy-ziemi': 'ruchy', 'geografia/uklad-sloneczny': 'kosmos',
    'geografia/jaki-to-krajobraz': 'krajobraz-gra', 'geografia/panstwa-i-stolice-swiata': 'swiat-gra', 'geografia/konkurs-geograficzny': 'konkurs',
    'geografia/polska-z-lotu-ptaka': 'polska-gra', 'geografia/gdzie-to-jest': 'gdzie-gra', 'geografia/hawajska-dla-kotka': 'pizza-gra', 'geografia/wyprawa-na-szczyt': 'szczyt-gra', 'biologia/skladanie-czlowieka': 'czlowiek-gra', 'biologia/epidemia': 'epidemia', 'biologia/nastepny-prosze': 'lekarz-gra',
    'biologia/konkurs-biologiczny': 'konkurs-bio', 'biologia/komorki': 'komorki', 'biologia/podzial-komorki': 'podzial',
    'biologia/dna': 'dna', 'biologia/laboratorium': 'laboratorium', 'biologia/uklady-narzadow': 'uklady',
    'biologia/klucz-do-oznaczania': 'klucz', 'biologia/taksonomia': 'taksonomia', 'biologia/krzyzowki-genetyczne': 'genetyka',
    'biologia/dobor-naturalny': 'dobor', 'biologia/lancuchy-pokarmowe': 'lancuchy', 'przyroda/materia-pod-lupa': 'materia',
    'krzyzowka': 'gen-krzyzowki-geo', 'wykresy-i-tabele': 'wykresy-geo',
}
# ten sam plik otwierany z innym parametrem pokazuje inną ikonę: plik: (parametr, wartość, ikona)
WARIANTY = {
    'geografia/kalkulator-skali-i-czasu': ('czesc', 'czas', 'czas'),
    'geografia/uklad-sloneczny': ('tab', 'ksiezyc', 'ksiezyc'),
    'geografia/dane-o-panstwach': ('tab', 'gra', 'panstwa-gra'),
    'biologia/taksonomia': ('tab', 'gra', 'taksonomia-gra'),
    'wykresy-i-tabele': ('przedmiot', 'bio', 'wykresy-bio'),
    'krzyzowka': ('przedmiot', 'bio', 'gen-krzyzowki-bio'),
}
RYSUNKI = dict(re.findall(r"^  '([\w-]+)':'(<.*>)',$", (ROOT / 'index.html').read_text(encoding='utf-8').split('const IKONY = {')[1].split('\n};')[0], re.M))
POMIN = {'index', '404', 'dolacz/index', 'googlea5f9242020871ca4'}
A, B = '<!--skora-->', '<!--/skora-->'
FONT = 'https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,400..800&display=swap'


def paleta(c, ciemna):
    """Te same kolory pod wszystkimi nazwami zmiennych, jakich używają narzędzia."""
    v = {'--bg': c['bg'], '--paper': c['paper'], '--panel': c['paper'], '--card': c['paper'], '--ink': c['ink'], '--muted': c['mut'],
         '--line': c['line'], '--soft': c['soft'], '--stage': c['paper'], '--focus': 'var(--zs)', '--chip': c['soft'], '--accs': c['soft'],
         '--slot': c['bg'], '--band': c['soft'], '--bandt': c['line'],
         '--acc': 'var(--zs)', '--acc-t': 'var(--zs)', '--accent': 'var(--zs)', '--acc-ink': 'var(--zst)', '--accent-ink': 'var(--zst)'}
    return v, ('dark' if ciemna else 'light')

JASNA = dict(bg='#e9ecc9', paper='#fbfcf1', ink='#131a10', mut='#4a5436', line='#bfc68d', soft='#dde2b0')
CIEMNA = dict(bg='#1b2111', paper='#262e18', ink='#eaefc9', mut='#b6bf90', line='#4a5529', soft='#333d20')
KOLOR = {'geo': ('#0a4263', '#93c9ea'), 'bio': ('#6b1f2a', '#f2aab2'), 'prz': ('#1f4a17', '#a5d88f')}


def zmienne(plik, ciemna):
    v, sch = paleta(CIEMNA if ciemna else JASNA, ciemna)
    if 'konkurs' in plik:                      # tu --paper jest tłem strony, a kolor --acc oznacza etap konkursu
        v['--paper'] = v['--bg']
        for k in ('--acc', '--acc-t', '--acc-ink'): v.pop(k)
    if plik == 'biologia/uklady-narzadow':     # --acc to kolor wybranego układu narządów
        v.pop('--acc')
    if plik == 'geografia/generator-map-konturowych':
        v.pop('--stage')
    return ''.join(f'{k}:{x}!important;' for k, x in v.items()) + f'color-scheme:{sch}'


def proste_rogi(html):
    """Lista reguł narzędzia z zaokrągleniem w px/rem; koła (50% albo równe boki) zostają kołami."""
    css = re.sub(r'/\*.*?\*/', '', '\n'.join(re.findall(r'<style(?! id="zun-(?:skora|ikony|nowa))[^>]*>(.*?)</style>', html, re.S)), flags=re.S)
    out = []
    for sel, dekl in re.findall(r'([^{}]+)\{([^{}]*)\}', css):
        r = re.search(r'border(?:-[a-z]+)*-radius:([^;]+)', dekl)
        sel = ' '.join(sel.split())
        if not r or '%' in r.group(1) or re.search(r'site-bar|report-link|thumb|track|range|^@|^from|^to', sel): continue
        w, h = re.search(r'(?<![\w-])width:([^;]+)', dekl), re.search(r'(?<![\w-])height:([^;]+)', dekl)
        if w and h and w.group(1) == h.group(1): continue
        if sel not in out: out.append(sel)
    return '\n'.join(s + '{border-radius:0!important}' for s in out)


def ciemne(css):
    """CIEMNE{reguły} -> te same reguły dla ciemnego motywu (wybranego i systemowego)."""
    def zam(m):
        reg = lambda pre: re.sub(r'([^{}]+)(\{[^{}]*\})', lambda s: ','.join(pre + ' ' + x for x in s[1].split(',')) + s[2], m[1])
        return reg(':root[data-theme=dark]') + '@media (prefers-color-scheme:dark){' + reg(':root:not([data-theme=light])') + '}'
    return re.sub(r'CIEMNE\{((?:[^{}]*\{[^{}]*\})+)\}', zam, css)


def styl(plik, html):
    dom = 'bio' if plik.startswith('biologia') else 'prz' if plik.startswith('przyroda') else 'geo'
    j = lambda d: f'--zs:{KOLOR[d][0]};--zst:#fff'
    c = lambda d: f'--zs:{KOLOR[d][1]};--zst:#131a10'
    r = ''
    for d in [dom] + [x for x in KOLOR if x != dom]:
        s = '' if d == dom else f'[data-zs={d}]'
        r += (f':root{s}{{{j(d)}}}@media (prefers-color-scheme:dark){{:root{s}:not([data-theme=light]){{{c(d)}}}}}:root{s}[data-theme=dark]{{{c(d)}}}')
    r += (f':root{{{zmienne(plik, False)}}}'
          f'@media (prefers-color-scheme:dark){{:root:not([data-theme=light]){{{zmienne(plik, True)}}}}}'
          f':root[data-theme=dark]{{{zmienne(plik, True)}}}')
    return f'<style id="zun-skora">@media screen{{{r}\n{CSS}\n{ciemne(DODATKI.get(plik, ""))}\n{proste_rogi(html)}\n}}@media print{{.zg-pas,.zg-ik,.zg-wlasna{{display:none!important}}}}</style>'


CSS = """
body{background:var(--bg)!important}
body,button,input,select,textarea{font-family:'Atkinson Hyperlegible',ZunIk,system-ui,sans-serif}
h1,h2,h3{font-family:'Bricolage Grotesque',ZunIk,'Atkinson Hyperlegible',system-ui,sans-serif!important}
.wrap:has(>.zg),#app:has(>.zg){padding-top:0!important}
.zg{--zp:0px;display:block!important;position:relative!important;isolation:isolate;border:0!important;padding:18px var(--zp) 24px!important;margin-top:0!important;margin-bottom:26px!important;color:#f3eee2!important;background:none!important}
.zg::before,.zg+.zg-zak::before{content:'';position:absolute;z-index:-1;inset:0;background:#101715;box-shadow:0 0 0 100vmax #101715;clip-path:inset(0 -100vmax)}
.zg-pas{min-height:36px;padding-right:110px}
.zg-pas a{font:800 17px/1.3 'Bricolage Grotesque',sans-serif;color:#f3eee2!important;text-decoration:none}
.zg-pas a:hover{text-decoration:underline;text-underline-offset:4px}
.zg :focus-visible,.zg+.zg-zak :focus-visible{outline:3px solid #c2cb68!important;outline-offset:2px}
.zg-ik{position:absolute;z-index:-1;inset:0;clip-path:inset(0 -100vmax var(--zd,0px));pointer-events:none;color:#c2cb68}
.zg-ik svg{position:absolute;right:calc(var(--zp) + var(--zi,104px));top:34px;width:200px;height:200px;overflow:visible;opacity:.34;transform:rotate(-7deg);fill:currentColor;stroke:none}
.zg:not(:has(.zg-jez)){--zi:8px}
.zg-ik .w2,html[data-zw] .zg-ik .w1{display:none}html[data-zw] .zg-ik .w2{display:block}
.zg-ik .s,.zg-ik .s3,.zg-ik .s4{fill:none;stroke:currentColor;stroke-width:6}.zg-ik .s4{stroke-width:4.5}.zg-ik .s3{stroke-width:3}
.zg-ik .o{fill:#101715}.zg-ik .ob{stroke:#101715;stroke-width:5}
.zg-ik .os,.zg-ik .os3,.zg-ik .os4,.zg-ik .os9{fill:none;stroke:#101715;stroke-width:6}.zg-ik .os4{stroke-width:4}.zg-ik .os3{stroke-width:3}.zg-ik .os9{stroke-width:10}
.zg h1,.zg .zg-tytul{font:800 clamp(34px,4.3vw,54px)/1.02 'Bricolage Grotesque',sans-serif!important;font-stretch:80%!important;letter-spacing:-.01em!important;font-variant-ligatures:none;color:#f3eee2!important;margin:6px 0 6px!important;max-width:calc(100% - 215px - var(--zi,104px))}
.zg p,.zg .brand small{display:block;color:#aeb8a4!important;margin:0!important;font-size:16px!important;max-width:64ch}
.zg .hr,.zg .hright{display:block!important}
.zg-jez{position:absolute!important;right:var(--zp);top:16px;margin:0!important;background:none!important;border:0!important;box-shadow:none!important;display:flex!important;gap:2px;padding:0!important}
.zg-jez button{min-width:40px;min-height:36px;padding:4px 8px!important;background:none!important;border:0!important;box-shadow:none!important;color:#aeb8a4!important;font:700 16px 'Atkinson Hyperlegible',sans-serif!important}
.zg-jez button[aria-pressed=true]{color:#c2cb68!important;text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:6px}
.zg-zak{clear:both;flex-wrap:wrap;gap:6px!important;margin:20px 0 0!important;padding:0!important;border:0!important;background:none!important}
.zg .zg-zak{margin-bottom:-24px!important}
.zg-zak button{background:#222d28!important;color:#f3eee2!important;border:0!important;box-shadow:none!important;border-radius:0!important;padding:12px 17px!important;font:700 16.5px/1.25 'Atkinson Hyperlegible',ZunIk,sans-serif!important}
.zg-zak button:hover{background:#31403a!important}
.zg-zak button:is([aria-selected=true],[aria-pressed=true],[aria-current=true]){background:var(--bg)!important;color:var(--ink)!important}
.zg:has(+.zg-zak){margin-bottom:0!important;padding-bottom:0!important}
.zg+.zg-zak{position:relative;margin:0 0 26px!important;padding:20px 0 0!important}
:has(>.zg+.zg-zak){isolation:isolate}.zg:has(+.zg-zak){isolation:auto;--zd:-66px}.zg:has(+.zg-zak)::before,.zg+.zg-zak::before{z-index:-2}
.zg+.zg-zak::before{top:-2px}
#site-bar,#report-link{background:#101715!important;border:0!important;border-radius:0!important;box-shadow:0 0 0 2px var(--bg)!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}
#site-bar{padding:0!important}
#site-bar a,#site-bar button,#report-link{border-radius:0!important;color:#f3eee2!important;transform:none!important}
html #site-bar #home-link{background:#c2cb68!important;color:#131a10!important}
#site-bar button:hover,#report-link:hover{background:#31403a!important}
/* znaczek Netlify siedzi w prawym dolnym rogu; gdy jest, „Zgłoś błąd” staje nad nim, a na telefonie także rozwijany pasek */
body:has(#nl-badge-frame) #report-link{bottom:72px}
@media (max-width:760px){body:has(#nl-badge-frame) #site-bar{bottom:72px}}
#site-bar button[aria-pressed=true]{background:#c2cb68!important;color:#131a10!important}
@media (max-width:640px){
.zg{padding-top:12px!important;margin-bottom:18px!important}.zg-pas a{font-size:15.5px}.zg-jez{top:4px}
.zg-ik svg{width:132px;height:132px;top:46px;right:calc(var(--zp) + 2px);opacity:.24}.zg:has(+.zg-zak){--zd:0px}
.zg h1,.zg .zg-tytul{font-size:34px!important;max-width:none}.zg p,.zg .brand small{font-size:15.5px!important}
.zg-zak{gap:4px!important;margin-top:14px!important}.zg+.zg-zak{margin-top:0!important}.zg-zak button{padding:10px 12px!important;font-size:15.5px!important}
}
"""
# poprawki pojedynczych narzędzi
DODATKI = {
    'geografia/dane-o-panstwach': '.lay>*{min-width:0}',
    'geografia/poziomice': '.gen>*{min-width:0}@media (max-width:900px){.gen aside{box-sizing:border-box;max-width:100%}.gen main svg{max-width:100%;height:auto}}',
    'geografia/demografia': '.pyr-left{min-width:0}@media (max-width:900px){.pyr-lay{grid-template-columns:minmax(0,1fr)!important}}',
    'biologia/taksonomia': 'CIEMNE{.feat h3{filter:brightness(2.6) saturate(.6)}}',
    'biologia/klucz-do-oznaczania': 'CIEMNE{.glist .cnt{color:color-mix(in srgb,var(--g) 45%,#fff)}}',
    'geografia/wspolrzedne-geograficzne': '.zg{--zp:20px}.rule{display:none}.step>div,.gen>*{min-width:0}@media (max-width:900px){.step svg{max-width:100%;height:auto}}',
    'krzyzowka': '.zg{--zp:20px}',
    'geografia/mapa-pogody': '.zg{--zp:22px}.zg .brand{display:block}.zg .brand svg{display:none}',
    'biologia/lancuchy-pokarmowe': '.zg .ttl{display:block}.zg .logo{display:none}body{font-family:"Atkinson Hyperlegible",system-ui,sans-serif}',
    'geografia/konkurs-geograficzny': 'body{font-family:"Atkinson Hyperlegible",system-ui,sans-serif!important}',
    'biologia/konkurs-biologiczny': 'body{font-family:"Atkinson Hyperlegible",system-ui,sans-serif!important}',
    'biologia/uklady-narzadow': '.zg .ctl{display:block;margin-top:14px}.zg #lvl{border-color:#4a5650}.zg #lvl button{background:#222d28;color:#f3eee2}.zg #lvl button[aria-pressed=true]{background:#c2cb68;color:#131a10}CIEMNE{.sysinfo h2,.also button{color:color-mix(in srgb,var(--acc) 50%,#fff)}}',
    'geografia/generator-map-konturowych': '.zg.zg{--zd:0px;--zi:104px}.zg{--zp:22px;flex:none;margin-bottom:0!important}.modebar.zg-zak{padding:14px 22px 0!important;margin:0!important;display:flex;position:static!important;background:#101715!important}.modebar.zg-zak::before{display:none}body{position:relative}html[data-tryb] .modebar.zg-zak{padding:0!important}.modebar .zg-jez{right:22px;z-index:2}.modebar .zg-jez button{background:none!important;color:#aeb8a4!important;padding:4px 8px!important}.modebar .zg-jez button[aria-pressed=true]{color:#c2cb68!important;background:none!important}.modebar>b{color:#aeb8a4;align-self:center}aside .app-t{font-size:1.5rem}@media (min-width:901px){#viewer:not(:fullscreen),.app{height:calc(100vh - 138px);min-height:520px}}',
}


# Pokój nauczycielski: narzędzia działają w ramce z własnym paskiem, więc dostają tylko paletę, kroje i proste rogi.
# Sama strona logowania z listą (zaplecze/index.html) ma ten wygląd wpisany na stałe.
ZAPLECZE_CSS = """
body,button,input,select,textarea{font-family:'Atkinson Hyperlegible',ZunIk,system-ui,sans-serif}
body{background:var(--bg)!important;color:var(--ink)!important}
:focus-visible{outline-color:var(--ink)!important}
"""
ZAPLECZE = {
    'zaplecze/quiz': '.gseg button[aria-pressed=true]{background:#101715}CIEMNE{.gseg button[aria-pressed=true]{background:#c2cb68;color:#131a10}}',
    'zaplecze/minutnik': """#t{font:800 min(35vw,54vh)/.95 'Bricolage Grotesque',system-ui,sans-serif;font-stretch:80%;letter-spacing:-.01em;display:flex;justify-content:center}#t span{width:1ch;text-align:center}
#t.end{color:light-dark(#8a1420,#ff9d9d)}
button{font:700 1.15rem 'Atkinson Hyperlegible',ZunIk,sans-serif;background:var(--paper);color:var(--ink);border:2px solid var(--line);padding:13px 20px}
button:hover{border-color:var(--ink)}button.main{background:#101715;color:#f3eee2;border-color:#101715;min-width:7.5em}CIEMNE{button.main{background:#c2cb68;color:#131a10;border-color:#c2cb68}}""",
    'zaplecze/grupy': """h2,h3,.gname,summary{font-stretch:92%}
#go .main{background:#c2cb68;color:#131a10;border-color:#c2cb68;font-size:1.2rem}#go .main:hover{border-color:#131a10}
#hint{border:0;background:var(--paper)}#hint h2{font-size:1.9rem;line-height:1.1}
.card{border-width:0;border-top-width:8px}.chip{border-color:transparent}dialog{border:0}
#proj .top{background:#101715;color:#f3eee2;border:0}#proj .top button,#proj .top select{background:#222d28;color:#f3eee2;border-color:#222d28}#proj .top button.main{background:#c2cb68;color:#131a10}
.pc{border-width:0;border-top-width:.35em}""",
    'zaplecze/mapa-migracji': """aside h1{font-size:1.5rem;line-height:1.05;font-stretch:84%;padding-top:18px}
.who:hover{background:var(--soft)}.btn,#dlmenu a{background:var(--paper)}.btn:hover,#dlmenu a:hover{background:var(--soft)}
#views{background:var(--soft);padding:0}#views button{padding:7px 11px}@media (max-width:640px){#views{flex-wrap:wrap}}#views button:hover{text-decoration:underline;text-underline-offset:3px}
#legend b,#info .x:hover,#info .hd .mv:hover,#info .hd .fl:hover,#pinfo .fk{background:var(--soft)}
#info{background:var(--paper);box-shadow:0 6px 24px rgba(16,23,21,.22)}#info .go{color:#0a4263}#info .ask,#info .alt-btn{background:var(--soft);border-color:var(--line)}
#info .hd .mv,#info .hd .fl,#info .arow .aw{color:var(--muted)}#info .arow{border-color:var(--line)}.btn.main:hover{background:#31403a}.btn.main.on:hover{background:var(--soft)}""",
}


def naloz_zaplecze(plik, t):
    zm = lambda c: ''.join(f'{k}:{x}!important;' for k, x in paleta(CIEMNA if c else JASNA, c)[0].items()) + ('--zs:#c2cb68;--zst:#131a10;color-scheme:dark' if c else '--zs:#131a10;--zst:#f3eee2;color-scheme:light')
    r = f':root{{{zm(False)}}}'
    if 'mapa' not in plik:      # mapa migracji ma tylko jasną wersję
        r += f'@media (prefers-color-scheme:dark){{:root:not([data-theme=light]){{{zm(True)}}}}}:root[data-theme=dark]{{{zm(True)}}}'
    k = t.index('</head>')
    return (t[:k] + A + f'<link rel="stylesheet" href="{FONT}"><style id="zun-skora">@media screen{{{r}{ZAPLECZE_CSS}{ciemne(ZAPLECZE[plik])}\n{proste_rogi(t)}}}</style>' + B + t[k:])


def zdejmij(t):
    t = re.sub(re.escape(A) + '.*?' + re.escape(B), '', t, flags=re.S)
    for k in ('zg-jez', 'zg-zak', 'zg'):
        t = re.sub(r' class="' + k + '"', '', t)
        t = re.sub(r'(class="[^"]*?) ' + k + r'(?=[ "])', r'\1', t)
    return t


def klasa(tag, k):
    return re.sub(r'class="([^"]*)"', rf'class="\1 {k}"', tag, count=1) if 'class="' in tag else re.sub(r'^<(\w+)', rf'<\1 class="{k}"', tag)


def naloz(plik, t):
    b = t.index('<body')
    glowa, cialo = t[:b], t[b:]
    gleb = '../' if '/' in plik else ''
    w = WARIANTY.get(plik)
    svg = lambda ik, k='': f'<svg{k} viewBox="0 0 100 100">{RYSUNKI[ik]}</svg>'
    ik = IKONA.get(plik)
    zn = (svg(ik, ' class="w1"') + svg(w[2], ' class="w2"') if w else svg(ik)) if ik else ''
    if gleb == '' or w:
        js = ("<script>(function(){var q=new URLSearchParams(location.search),h=document.documentElement;"
              + ("if(q.get('przedmiot')==='bio')h.setAttribute('data-zs','bio');" if gleb == '' else '')
              + (f"if(q.get('{w[0]}')==='{w[1]}')h.setAttribute('data-zw','1');" if w else '') + "})();</script>")
    else: js = ''
    gora = (f"{A}<div class=\"zg-pas\"><a href=\"{gleb}index.html\" onclick=\"var h=document.getElementById('home-link');if(h)this.href=h.href\">"
            f"<span data-zg-n>Powrót</span></a></div>" + (f'<div class="zg-ik" aria-hidden="true">{zn}</div>' if zn else '') + B)
    # pierwszy skrypt narzędzia jest za górą strony, więc szukamy tylko przed nim
    s = cialo.find('<script'); przed, po = (cialo[:s], cialo[s:]) if s > 0 else (cialo, '')
    if 'konkurs' in plik:       # brak <header>: tytuł i opis dostają własną ramę
        przed, n = re.subn(r'(<div class="wrap">\s*)(<h1>.*?</h1>\s*<p class="lead">.*?</p>)', lambda m: f'{m[1]}{A}<div class="zg">{B}{gora}{m[2]}{A}</div>{B}', przed, count=1, flags=re.S)
    elif plik == 'geografia/generator-map-konturowych':
        tyt = '<div class="zg-tytul"><span class="zg-pl">Mapa Polski</span></div>'
        przed, n = re.subn(r'<nav class="modebar"', f'{A}<div class="zg zg-wlasna">{B}{gora}{A}{tyt}</div>{B}<nav class="modebar zg-zak"', przed, count=1)
    else:
        m = re.search(r'<header[^>]*>|<div class="top">', przed)
        n = bool(m)
        if m: przed = przed[:m.start()] + klasa(m[0], 'zg') + gora + przed[m.end():]
    if not n: raise SystemExit(f'{plik}: nie znalazłem góry strony')
    # przełącznik języka i zakładki
    przed = re.sub(r'<div class="(?:lang|seg langseg)"[^>]*>', lambda m: klasa(m[0], 'zg-jez'), przed, count=1)
    if plik == 'biologia/uklady-narzadow':
        przed = re.sub(r'<div class="seg"(?=[^>]*Język)[^>]*>', lambda m: klasa(m[0], 'zg-jez'), przed, count=1)
    if 'zg-zak' not in przed:
        przed = re.sub(r'<(?:div|nav) class="(?:tabs|main-tabs|groups)"[^>]*>|<div id="tabs"[^>]*>', lambda m: klasa(m[0], 'zg-zak'), przed, count=1)
    font = f'<link rel="stylesheet" href="{FONT}">'
    nazwa = "<script>(function(){var h=document.documentElement;function s(){var e=h.lang==='en';document.querySelectorAll('[data-zg-n]').forEach(function(x){x.textContent=e?'Back':'Powrót'});document.querySelectorAll('.zg-pl').forEach(function(x){x.textContent=e?'Map of Poland':'Mapa Polski'})}s();new MutationObserver(s).observe(h,{attributes:true,attributeFilter:['lang']})})();</script>"
    k = glowa.find('<style id="zun-nowa">')   # narzędzia z globusową sceną poprawiają skórę, więc ich style są po niej
    if k < 0: k = glowa.index('</head>')
    glowa = glowa[:k] + A + font + js + styl(plik, glowa + cialo) + B + glowa[k:]
    k = po.rindex('</body>')
    return glowa + przed + po[:k] + A + nazwa + B + po[k:]


def main():
    zdejm = '--zdejmij' in sys.argv
    for p in sorted(ROOT.rglob('*.html')):
        plik = p.relative_to(ROOT).with_suffix('').as_posix()
        if plik in POMIN or plik.startswith('zaplecze') and plik not in ZAPLECZE: continue
        t = p.read_text(encoding='utf-8'); n = zdejmij(t)
        if not zdejm: n = (naloz_zaplecze if plik in ZAPLECZE else naloz)(plik, n)
        if n != t: p.write_text(n, encoding='utf-8')
        print(('zdjęta  ' if zdejm else 'nałożona'), plik, '' if plik in IKONA or plik in ZAPLECZE else '(brak ikony)')


if __name__ == '__main__': main()
