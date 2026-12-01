# Podstrony oferty wg uwag p. Anety z 1.12: kategorie Oferty, wycieczki szkolne kraj > region > oferta,
# podstrony Dla firm / Dla grup / Dla Ciebie, aktualne wyjazdy z tekstami z obecnej strony, rezerwacja.
# Wykonywane z gen.py (korzysta z jego funkcji: zapisz, ph, img, cta, okr, DUZE...).
import json as _json
from dane_oferty import OFERTY, TEKSTY
ZS = _json.load(open(os.path.join(B, 'zdjecia_stare.json'), encoding='utf-8'))
for _v in ZS.values():
    for _z in _v:
        _z['n'] = _z['n']

def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def zdj(page, minw=700):
    return [z for z in ZS.get(page, []) if z['w'] >= minw]

def okladka(page, k=0):
    L = [z for z in zdj(page, 1400) if z['w'] > z['h']] or [z for z in zdj(page, 900) if z['w'] > z['h']] or zdj(page, 600)
    return L[k % len(L)]['n'] if L else None

def tresc(paras, extra=''):
    return '<div class="tresc">' + ''.join(f'<p>{esc(t)}</p>' for t in paras) + extra + '</div>'

def galeria(p, names, alt, h2='Z naszych wyjazdów', szary=False, lead=''):
    if not names: return ''
    a = ''.join(f'<a href="{p}{DUZE(n)}" data-lb="{p}{DUZE(n)}">{img(p, n, f"{alt} - zdjęcie {i + 1}", "(max-width:560px) 46vw, (max-width:900px) 31vw, 23vw")}</a>' for i, n in enumerate(names))
    ld = f'<p>{lead}</p>' if lead else ''
    return f'<section class="sek{" szary" if szary else ""}" aria-label="{h2}"><div class="wrap"><div class="glowa"><div><h2>{h2}</h2>{ld}</div></div><div class="galx" data-grupa>{a}</div></div></section>'

def kafel(p, href, n, alt, t, s='', i='Zobacz'):
    im = img(p, n, alt, '(max-width:560px) 92vw, (max-width:1100px) 46vw, 23vw') if n else ''
    sp = f'<span>{s}</span>' if s else ''
    ii = f'<i>{i}</i>' if i and href else ''
    if href:
        return f'<a class="kar" href="{p}{href}">{im}<div class="metka"><h3>{t}</h3>{sp}{ii}</div></a>'
    return f'<div class="kar">{im}<div class="metka"><h3>{t}</h3>{sp}</div></div>'

def kafle(items, trzy=False):
    return f'<div class="kafle{" trzy" if trzy else ""}">' + ''.join(items) + '</div>'

def sek(inner, szary=False, id_='', label=''):
    i = f' id="{id_}"' if id_ else ''
    l = f' aria-label="{label}"' if label else ''
    return f'<section class="sek{" szary" if szary else ""}"{i}{l}><div class="wrap">{inner}</div></section>'

def glowa(h2, lead='', id_=''):
    i = f' id="{id_}"' if id_ else ''
    return f'<div class="glowa"><div><h2{i}>{h2}</h2>' + (f'<p>{lead}</p>' if lead else '') + '</div></div>'

def naglowek(p, crumbs, h1, lead, n=None, alt='', btn='Zapytaj o wyjazd'):
    return ph(p, crumbs, h1, lead, n, alt, btn=btn)

# ---------------- oferta: strona programu ----------------
def karta_oferty(p, href, o, n, tag=''):
    pod = esc(o['pod'][0]) if o['pod'] else ''
    im = img(p, n, o['h1'], '(max-width:640px) 92vw, (max-width:1100px) 46vw, 31vw') if n else ''
    return (f'<a class="of" href="{p}{href}"><div class="im">{im}<span class="tg">{o["czas"]}</span></div>'
            f'<div class="tr"><h3>{esc(o["h1"])}</h3><p>{pod}</p><dl><dt>Czas</dt><dd>{o["czas"]}</dd><dt>Transport</dt><dd>{o["tr"]}</dd></dl>'
            f'<div class="prog">Zobacz program</div></div></a>')

def blok_sek(s):
    h = s['h']
    ps = s['p']
    out = f'<h2>{esc(h)}</h2>' if h.lower() not in ('program wycieczki', 'przykładowy program wycieczki', 'program', 'przykładowy program', 'przykładowy szkic programu', 'proponowany program', 'przykładowy zarys programu') else f'<h2>{esc(h)}</h2>'
    body = ''
    bl = [t for k, t in ps if k == 'b']
    pp = [t for k, t in ps if k == 'p']
    for k, t in ps:
        if k == 'p': body += f'<p>{esc(t)}</p>'
    if bl: body += '<ul class="punkty">' + ''.join(f'<li>{esc(t)}</li>' for t in bl) + '</ul>'
    return out + (f'<div class="blok-p">{body}</div>' if body else '')

def strona_programu(slug, p, crumbs, o, gal, kierunek, akt, wstecz):
    galh = ''
    if gal:
        galh = '<div class="ofgal" data-grupa>' + ''.join(f'<a href="{p}{DUZE(n)}" data-lb="{p}{DUZE(n)}">{img(p, n, f"{o["h1"]} - zdjęcie {i + 1}", "(max-width:640px) 100vw, 40vw" if i == 0 else "(max-width:640px) 84vw, 20vw", lazy=i > 0, extra="" if i else " fetchpriority=\"high\"")}</a>' for i, n in enumerate(gal[:3])) + '</div>'
    lead = ' '.join(esc(x) for x in o['pod'])
    tre = ''
    if o['intro']:
        tre += '<div class="blok-p">' + ''.join(f'<p>{esc(t)}</p>' for t in o['intro']) + '</div>'
    dni = []
    def zamknij_dni():
        nonlocal tre, dni
        if dni:
            tre += '<ol class="dni">' + ''.join(dni) + '</ol>'
            dni = []
    for s in o['secs']:
        if s['t'] == 'd':
            dni.append(f'<li data-n="{s["n"]}"><p>{esc(s["x"])}</p></li>')
        elif s['t'] == 'u':
            dni.append(f'<li class="uw"><p>{esc(s["x"])}</p></li>')
        else:
            zamknij_dni()
            tre += blok_sek(s)
    zamknij_dni()
    tre = tre.replace('<h2>', '<h2>', 1)
    pob = f'<div class="pobierz"><a href="{o["pdf"]}" rel="noopener">Pobierz ofertę w PDF <span>PDF</span></a></div>'
    main = f'''<section class="ph bez" aria-labelledby="h1"><div class="wrap"><div>{okr(p, *crumbs)}<h1 id="h1">{esc(o["h1"])}</h1><p class="lead">{lead}</p></div></div></section>
<section class="sek" aria-label="Program"><div class="wrap">{galh}<div class="ofg"><div>{tre}{pob}</div>
<aside class="fakt-o ramka" aria-label="Najważniejsze informacje"><h3>W skrócie</h3><dl><dt>Kierunek</dt><dd>{kierunek}</dd><dt>Czas</dt><dd>{o["czas"]}</dd><dt>Transport</dt><dd>{o["tr"]}</dd><dt>Cena</dt><dd>wycena pod Waszą grupę</dd></dl><a class="btn" href="{p}zapytaj/">Zapytaj o ten wyjazd</a><a class="btn jas" href="{p}{wstecz[0]}">{wstecz[1]}</a></aside></div></div></section>'''
    main += cta(p, 'Chcecie ten program po swojemu?', 'Zmienimy kolejność, dołożymy atrakcje albo warsztaty. Napiszcie, ile osób i kiedy - przygotujemy wycenę.')
    opis = (o['pod'][0] if o['pod'] else o['h1'])
    zapisz(slug, p, akt, f'{o["h1"]} - program {o["czas"]} | Salut Voyages', esc(f'{o["h1"]}: {opis}. Program dzień po dniu, wycena pod grupę.')[:300], main)

# ---------------- wycieczki szkolne: kraje, regiony, oferty ----------------
def OFx(prefix):
    for k, v in OFERTY.items():
        if k.startswith(prefix): return v
    raise KeyError(prefix)

SZK = [
 dict(s='polska', t='Polska', sub='Wycieczki 1-2 i 3-5 dniowe, zielone szkoły', tx='polska', fot='wycieczki12dniowe', reg=[
   dict(s='wycieczki-1-2-dniowe', t='Wycieczki 1-2 dniowe', sub='Warszawa, Łódź, Kraków, Gdańsk, Wrocław, Kazimierz Dolny, Toruń...', tx='wycieczki12dniowe', fot='wycieczki12dniowe',
        of=['warszawa-', 'suntago-', 'kazimierz_dolny-', 'torun-', 'Lublin-', 'Borysew-']),
   dict(s='wycieczki-3-5-dniowe', t='Wycieczki 3-5 dniowe', sub='Trójmiasto, Bałtyk, Góry, Mazury, Roztocze, Podlasie, Kaszuby, Energylandia, Suntago, Termy...', tx='wycieczki35dniowe', fot='wycieczki35dniowe',
        of=['Energylandia-', 'Gory-swietokrzyskie-', 'wycieczka-szkolna-Mazury-Warmia', 'Wycieczka-szkolna-na-Mazury', 'wycieczka-szkolna-do-Gdanska', 'Poznan-', 'wycieczka-szkolna-na-Podlasie']),
   dict(s='dla-nauczycieli', t='Dla nauczycieli', sub='Wyjazdy integracyjne dla nauczycieli', link='dla-szkol/dla-nauczycieli/', fot='dlanauczycieli')]),
 dict(s='francja', t='Francja i Szwajcaria', sub='Paryż, Normandia, Alzacja, Lazurowe, Alpy, Zamki nad Loarą', tx='francja', fot='paryz', reg=[
   dict(s='paryz', t='Paryż, Disneyland...', sub='Wycieczki szkolne do Paryża, Wersalu, Disneylandu, Parku Asterix', tx='paryz', fot='paryz', of=['Paryz-']),
   dict(s='normandia-i-bretania', t='Normandia i Bretania', sub='Wycieczki do Normandii i Bretanii', tx='normandia', fot='normandia', of=['Normandia-']),
   dict(s='alzacja', t='Alzacja', sub='Wycieczki szkolne do Alzacji', tx='alzacja', fot='alzacja', of=['alzacja-']),
   dict(s='lazurowe-wybrzeze-i-prowansja', t='Lazurowe i Prowansja', sub='Riwiera Francuska, Monako, Prowansja, Riwiera Włoska', tx='lazurowe', fot='lazurowe', of=['Lazurowe-']),
   dict(s='alpy-i-szwajcaria', t='Alpy i Szwajcaria', sub='Alpy Francuskie, Szwajcaria, CERN, czerwony pociąg...', tx='szwajcaria', fot='szwajcaria', of=['Szwajcaria-']),
   dict(s='zamki-nad-loara', t='Zamki nad Loarą', sub='Wycieczki szkolne do Doliny Loary i okolic', tx='zamkinadloara', fot='zamkinadloara', of=[])]),
 dict(s='belgia-holandia-luksemburg', t='Belgia i Holandia', sub='Wycieczki szkolne do Belgii, Holandii i Luksemburga', tx='holandia', fot='holandia',
      of=['Belgia-Holandia-wycieczka-szkolna-do-belgii', 'Belgia-Holandia-wycieczka-szkolna-do-Brukseli']),
 dict(s='balkany-i-rumunia', t='Bałkany i Rumunia', sub='Chorwacja, Czarnogóra, Albania, Serbia, Słowenia, Grecja i Rumunia', tx='chorwacja', fot='chorwacja', of=['Chorwacja-']),
 dict(s='czechy-slowacja-wegry', t='Czechy i Węgry', sub='Czechy, Słowacja, Węgry', tx='czechyiwegry', fot='czechy', reg=[
   dict(s='czechy-i-slowacja', t='Czechy i Słowacja', sub='Praga, Skalne Miasto, Morawski Kras, Krumlov, Brno, Ostrawa, Poprad...', tx='czechy', fot='czechy', of=['Praga-']),
   dict(s='wegry', t='Węgry', sub='Budapeszt, Miszkolc, Eger, Tokaj, Balaton...', tx='wegry', fot='wegry', of=['Budapeszt-'])]),
 dict(s='dania-i-szwecja', t='Dania i Szwecja', sub='Wycieczki szkolne do Danii i Szwecji', tx='dania', fot='dania', of=['Dania-']),
 dict(s='hiszpania-i-portugalia', t='Hiszpania i Portugalia', sub='Wycieczki szkolne do Hiszpanii i Portugalii', tx=None, kr='hiszpania', fot='wycieczki-szkolne', fk=8),
 dict(s='kraje-baltyckie-i-norwegia', t='Kraje Bałtyckie i Norwegia', sub='Łotwa, Litwa, Estonia, Finlandia, Szwecja i Norwegia', tx=None, kr='baltyckie', fot='wycieczki-szkolne', fk=7),
 dict(s='niemcy-i-austria', t='Niemcy i Austria', sub='Wycieczki szkolne do Niemiec i Austrii', tx='niemcyiaustria', fot='niemcy', reg=[
   dict(s='niemcy', t='Niemcy', sub='Wycieczki szkolne do Berlina, Drezna, Bawarii, miast hanzeatyckich...', tx='niemcy', fot='niemcy', of=['Berlin-']),
   dict(s='austria', t='Austria', sub='Wycieczki szkolne do Wiednia, Salzburga, Innsbrucka...', tx='austria', fot='austria', of=['wieden-wycieczka'])]),
 dict(s='wielka-brytania-i-malta', t='Wielka Brytania i Malta', sub='Anglia, Szkocja, Irlandia i Malta', tx=None, kr='wielka-brytania', fot='wycieczki-szkolne', fk=9),
 dict(s='wlochy-i-szwajcaria', t='Włochy + Czerwony Pociąg', sub='Wycieczki szkolne do Włoch, Szwajcarii i Liechtensteinu + Bernina Express', tx='wlochy', fot='wlochy',
      of=['Wlochy-wycieczka-szkolna-do-Wloch', 'Wlochy-wycieczka-szkolna-do-wloch']),
]
NAUCZ_OF = ['wyjazd-integracyjny-dla-nauczycieli-do-zamoscia', 'wyjazd-integracyjny-dla-nauczycieli-do-kazimierza', 'wisla-szczyrk', 'budapeszt-wyjazd', 'wieden-wyjazd']

def fot_kraj(k):
    if k.get('fk') is not None:
        L = ZS.get(k['fot'], [])
        return L[k['fk']]['n'] if k['fk'] < len(L) else None
    return okladka(k['fot'])

FR_EXTRA = None  # sekcje z tekstami p. Anety (wstawiane na stronie Francji)

def lista_ofert(p, base, prefixes, fotpage):
    fots = [z['n'] for z in zdj(fotpage, 1000) if z['w'] > z['h']] or [z['n'] for z in zdj(fotpage, 700)]
    kart = ''
    for i, pre in enumerate(prefixes):
        o = OFx(pre)
        n = fots[(i * 3 + 1) % len(fots)] if fots else None
        kart += karta_oferty(p, base + o['slug'] + '/', o, n)
    return f'<div class="oflista">{kart}</div>'

def strony_programow(base, p_of, crumbs_base, prefixes, fotpage, kierunek, akt, wstecz):
    fots = [z['n'] for z in zdj(fotpage, 1000)] or [z['n'] for z in zdj(fotpage, 700)]
    for i, pre in enumerate(prefixes):
        o = OFx(pre)
        g = fots[(i * 3 + 1) % len(fots):] + fots[:(i * 3 + 1) % len(fots)] if fots else []
        strona_programu(base + o['slug'], p_of, crumbs_base + [f'<b>{esc(o["h1"].split(" - ")[0])}</b>'], o, g[:3], kierunek, akt, wstecz)

DS = 'dla-szkol/'
def strona_regionu(kraj, r):
    slug = f'{DS}{kraj["s"]}/{r["s"]}'
    p = '../../../'
    crumbs = [f'<a href="{p}{DS}">Dla szkół</a>', f'<a href="{p}{DS}{kraj["s"]}/">{kraj["t"]}</a>', f'<b>{r["t"]}</b>']
    tx = TEKSTY[r['tx']]
    lead, reszta = tx[0], tx[1:]
    main = naglowek(p, crumbs, r['t'].replace('...', ''), esc(lead), okladka(r['fot']), f'{r["t"]} - zdjęcie z wyjazdu')
    if reszta: main += sek(tresc(reszta))
    if r.get('of'):
        main += sek(glowa('Przykładowe propozycje', 'Każdy program dopasujemy do Waszej grupy. Na końcu każdej oferty jest plik PDF do pobrania.') + lista_ofert(p, f'{DS}{kraj["s"]}/{r["s"]}/', r['of'], r['fot']), szary=True)
    else:
        main += sek(glowa('Program dla Waszej grupy', 'Przykładowy program przygotujemy pod Waszą klasę. Napiszcie, ile osób i kiedy.') + f'<a class="btn" href="{p}zapytaj/">Zapytaj o program</a>', szary=True)
    main += galeria(p, [z['n'] for z in zdj(r['fot'])], r['t'])
    main += cta(p, 'Zaplanujmy wycieczkę dla Waszej klasy', 'Napiszcie, ile osób, kiedy i co chcecie zobaczyć - przygotujemy program i wycenę.')
    zapisz(slug, p, 'dla-szkol', f'{r["t"].replace("...", "")} - wycieczki szkolne | Salut Voyages', esc(f'{r["sub"]}. ' + lead)[:300], main)
    if r.get('of'):
        p2 = '../../../../'
        cb = [f'<a href="{p2}{DS}">Dla szkół</a>', f'<a href="{p2}{DS}{kraj["s"]}/">{kraj["t"]}</a>', f'<a href="{p2}{slug}/">{r["t"].replace("...", "")}</a>']
        strony_programow(slug + '/', p2, cb, r['of'], r['fot'], f'{kraj["t"]}, {r["t"].replace("...", "")}', 'dla-szkol', (slug + '/', f'Wróć: {r["t"].replace("...", "")}'))

def strona_kraju(k):
    slug = f'{DS}{k["s"]}'
    p = '../../'
    crumbs = [f'<a href="{p}{DS}">Dla szkół</a>', f'<b>{k["t"]}</b>']
    if k.get('tx'):
        tx = TEKSTY[k['tx']]
        lead, reszta = tx[0], tx[1:]
    else:
        g, o, _ = KR[k['kr']]
        lead, reszta = o, [f'Najczęstsze kierunki: {g}.', 'Program dopasujemy do Waszej klasy: z transportem, noclegami, przewodnikami i ubezpieczeniem.']
    h1 = {'francja': 'Wycieczki szkolne do Francji', 'polska': 'Wycieczki szkolne po Polsce'}.get(k['s'], k['t'] if k['s'] != 'wlochy-i-szwajcaria' else 'Włochy i Szwajcaria')
    if k['s'] == 'francja':
        lead = 'Biuro podróży z Warszawy - wycieczki szkolne do Francji i podróże szyte na miarę. Od 20 lat układamy wyjazdy dla szkół, firm, grup i osób prywatnych. Bez katalogu: każdy program szyty na miarę, pod Was.'
        reszta = TEKSTY['francja']
    main = naglowek(p, crumbs, h1, esc(lead), fot_kraj(k), f'{k["t"]} - zdjęcie z wyjazdu')
    tekst_kraju = sek(tresc(reszta), szary=bool(k.get('reg') or k.get('of')))
    if k['s'] == 'francja':
        tekst_kraju += FR_SEKCJE
    if not (k.get('reg') or k.get('of')): main += tekst_kraju
    if k.get('reg'):
        it = []
        for r in k['reg']:
            href = r.get('link') or f'{DS}{k["s"]}/{r["s"]}/'
            it.append(kafel(p, href, okladka(r['fot']), f'{r["t"]} - zdjęcie z wyjazdu', r['t'].replace('...', ''), r['sub']))
        main += sek(glowa('Wybierz region' if k['s'] != 'polska' else 'Wybierz wycieczkę', 'Kliknij region, a zobaczysz opis, zdjęcia i przykładowe programy.') + kafle(it, trzy=len(it) in (3, 6)))
        main += tekst_kraju
    elif k.get('of'):
        main += sek(glowa('Przykładowe propozycje', 'Każdy program dopasujemy do Waszej grupy. Na końcu każdej oferty jest plik PDF do pobrania.') + lista_ofert(p, f'{DS}{k["s"]}/', k['of'], k['fot']))
        main += tekst_kraju
    else:
        main += sek(glowa('Program dla Waszej grupy', 'Napiszcie, ile osób i kiedy, a przygotujemy przykładowy program i wycenę.') + f'<a class="btn" href="{p}zapytaj/">Zapytaj o program</a>', szary=True)
    if k.get('tx'):
        fots = [z['n'] for z in zdj(k['fot'])] if not k.get('reg') or k['s'] in ('polska',) else []
        if k['s'] == 'francja':
            fots = [z['n'] for z in zdj('paryz')][:4] + [z['n'] for z in zdj('normandia')][:3] + [z['n'] for z in zdj('alzacja')][:3] + [z['n'] for z in zdj('lazurowe')][:3] + [z['n'] for z in zdj('szwajcaria')][:3] + [z['n'] for z in zdj('zamkinadloara')][:4]
        elif k.get('reg') and k['s'] != 'polska':
            fots = sum(([z['n'] for z in zdj(r['fot'])][:6] for r in k['reg']), [])
        main += galeria(p, list(dict.fromkeys(fots)), k['t'], szary=bool(k.get('reg') or k.get('of')) and k['s'] != 'francja')
    main += cta(p, 'Zaplanujmy wycieczkę dla Waszej klasy', 'Napiszcie, ile osób, kiedy i co chcecie zobaczyć - przygotujemy program i wycenę.')
    zapisz(slug, p, 'dla-szkol', f'{h1} - {k["sub"]} | Salut Voyages', esc(f'{k["sub"]}. ' + lead)[:300], main)
    for r in k.get('reg', []):
        if not r.get('link'): strona_regionu(k, r)
    if k.get('of'):
        p2 = '../../../'
        cb = [f'<a href="{p2}{DS}">Dla szkół</a>', f'<a href="{p2}{slug}/">{k["t"]}</a>']
        strony_programow(slug + '/', p2, cb, k['of'], k['fot'], k['t'], 'dla-szkol', (slug + '/', f'Wróć: {k["t"]}'))

# sekcje z tekstami p. Anety (przeniesione ze strony glownej na strone wycieczek do Francji)
FR_SEKCJE = f'''<section class="sek" aria-labelledby="h-fr"><div class="wrap fr"><div>
<h2 id="h-fr">Francję pokazujemy taką, jaką sami kochamy</h2>
<p class="lead">Mamy polsko-francuskie zaplecze, a po Paryżu oprowadza rodowity Paryżanin. Opowiadamy o kuchni, szkole i codziennym życiu Francuzów, prowadzimy klasy ścieżkami, które zabiegani turyści zwykle omijają, a jeśli młodzież ma ochotę, robimy po drodze warsztaty z francuskiego.</p>
<ul class="kier" aria-label="Najczęstsze kierunki we Francji i krajach francuskojęzycznych"><li>Paryż <span>i Wersal</span></li><li>Normandia <span>i Bretania</span></li><li>Alzacja <span>i Strasburg</span></li><li>Lazurowe Wybrzeże <span>i Prowansja</span></li><li>Zamki <span>nad Loarą</span></li><li>Belgia, Luksemburg <span>i Szwajcaria</span></li></ul>
</div><div class="fr-z" data-grupa>
<figure><a href="../../img/f-orsay-900.webp" data-lb="../../img/f-orsay-900.webp">{img('../../', 'f-orsay', 'Hala Muzeum Orsay w Paryżu', '(max-width:1000px) 30vw, 16vw')}</a><figcaption>Muzeum Orsay</figcaption></figure>
<figure><a href="../../img/f-sacre-900.webp" data-lb="../../img/f-sacre-900.webp">{img('../../', 'f-sacre', 'Bazylika Sacré-Coeur na Montmartre', '(max-width:1000px) 30vw, 16vw')}</a><figcaption>Montmartre</figcaption></figure>
<figure><a href="../../img/f-strasburg-900.webp" data-lb="../../img/f-strasburg-900.webp">{img('../../', 'f-strasburg', 'Kanał i kwiaty w dzielnicy Petite France w Strasburgu', '(max-width:1000px) 30vw, 16vw')}</a><figcaption>Strasburg</figcaption></figure>
</div></div></section>
<section class="sek szary" aria-labelledby="h-dl"><div class="wrap"><div class="glowa"><div><h2 id="h-dl">Bez katalogu. Program szyty na miarę Waszej grupy</h2><p>Mamy sprawdzone programy i dwadzieścia lat doświadczenia, ale nie robimy masowych wyjazdów ani szablonowych programów. Każdy program dopasowujemy do Waszej grupy.</p></div></div>{pkt(DLACZEGO)}</div></section>
<section class="sek" id="bezpieczenstwo" aria-labelledby="h-bz"><div class="wrap"><div class="glowa"><div><h2 id="h-bz">Spokojna głowa nauczyciela i rodziców</h2><p>Programy szyjemy na miarę, ale zasady bezpieczeństwa są zawsze te same.</p></div></div>{pkt(BEZP)}<div class="dalej"><a class="btn" href="../../bezpieczenstwo/">Więcej o bezpieczeństwie</a></div></div></section>'''

def strona_szkol2():
    p = '../'
    tx = TEKSTY['wycieczki-szkolne']
    main = naglowek(p, ['<b>Dla szkół</b>'], 'Wycieczki szkolne, zagraniczne i krajowe', esc(tx[0]), okladka('paryz', 1), 'Klasa na wycieczce szkolnej w Paryżu',
                    btn='Zapytaj o wyjazd')
    main += sek(tresc(tx[1:]))
    it = [kafel(p, f'{DS}{k["s"]}/', fot_kraj(k), f'{k["t"]} - wycieczki szkolne', k['t'], k['sub']) for k in SZK]
    it.append(kafel(p, f'{DS}dla-nauczycieli/', okladka('dlanauczycieli'), 'Wyjazd integracyjny dla nauczycieli', 'Dla nauczycieli', 'Wyjazdy i imprezy integracyjne'))
    main += sek(glowa('Polska i zagranica', 'Najpierw Polska, potem Francja, Belgia, Luksemburg, Szwajcaria i dalej cała Europa. Kliknij kraj, a zobaczysz regiony, zdjęcia i przykładowe programy.', 'h-kraje') + kafle(it), szary=True, id_='kraje')
    main += f'''<section class="sek blok" id="projektowe" aria-labelledby="h-projektowe"><div class="wrap dwie"><div>
<h2 id="h-projektowe">Wycieczki projektowe</h2>
<p class="lead">Przy wyjazdach projektowych gotowy szablon z katalogu po prostu się nie sprawdza. Program opieramy na temacie, który realizuje klasa: warsztatach językowych, historii, sztuce albo nauce.</p>
<p class="lead">Najczęściej to Paryż w różnych wariantach (z Wersalem, Reims, Brukselą czy Strasburgiem), Lazurowe Wybrzeże z Monako, Normandia i Bretania, Alzacja i Zamki nad Loarą.</p>
<a class="btn" href="{p}{DS}francja/">Wycieczki szkolne do Francji</a>
</div>{fig(p, 'f-orsay', 'Hala Muzeum Orsay w Paryżu', SZ)}</div></section>
<section class="sek szary blok" id="erasmus" aria-labelledby="h-erasmus"><div class="wrap dwie"><div>
<h2 id="h-erasmus">Erasmus+ i FERS</h2>
<p class="lead">Szkoła dostała grant na wyjazd? Przejmujemy całą logistykę. Nie piszemy wniosku za szkołę, działamy jako wykonawca usługi po przyznaniu środków.</p>
<a class="btn" href="{p}zapytaj/">Zapytaj o wyjazd Erasmus+</a></div>
<div class="ramka"><h3>Co bierzemy na siebie</h3>{podk([('Transport', 'przeloty z odprawą grupową albo autokar na całej trasie, z transferami'), ('Noclegi i wyżywienie', 'hotele, hostele lub akademiki w budżecie grantu, posiłki z uwzględnieniem diet'), ('Logistyka na miejscu', 'dojazdy do szkół partnerskich, zakładów pracy i instytucji'), ('Program kulturowy', 'zwiedzanie z lokalnymi przewodnikami i bilety wstępu po zajęciach'), ('Dokumenty do rozliczenia', 'faktury i zestawienia kosztów zgodne z wymogami Narodowej Agencji Erasmus+')])}</div></div></section>
<section class="sek" aria-labelledby="h-dl2"><div class="wrap"><div class="glowa"><div><h2 id="h-dl2">Bez katalogu. Program szyty na miarę Waszej grupy</h2><p>Mamy sprawdzone programy i dwadzieścia lat doświadczenia, ale nie robimy masowych wyjazdów ani szablonowych programów. Każdy program dopasowujemy do Waszej grupy.</p></div></div>{pkt(DLACZEGO)}</div></section>
<section class="sek szary" aria-labelledby="h-bz2"><div class="wrap"><div class="glowa"><div><h2 id="h-bz2">Spokojna głowa nauczyciela i rodziców</h2><p>Programy szyjemy na miarę, ale zasady bezpieczeństwa są zawsze te same.</p></div></div>{pkt(BEZP)}<div class="dalej"><a class="btn" href="{p}bezpieczenstwo/">Więcej o bezpieczeństwie</a></div></div></section>
<section class="sek blok" id="dokumenty" aria-labelledby="h-dok"><div class="wrap dwie"><div><h2 id="h-dok">Dokumenty dla nauczyciela</h2><p class="lead">Komplet dokumentów do wyjazdu klasy, do pobrania od ręki. O tym, jak dbamy o uczniów w drodze, piszemy na stronie <a href="{p}bezpieczenstwo/">Bezpieczeństwo</a>.</p></div><div>{pliki(DOK[:3])}</div></div></section>'''
    main += cta(p, 'Nie widzisz swojego kierunku?', 'Nie mamy katalogu gotowych ofert. Napisz, kto jedzie, kiedy i co chcecie zobaczyć - przygotujemy program i wycenę.')
    zapisz('dla-szkol', p, 'dla-szkol', 'Wycieczki szkolne po Polsce, do Francji i po Europie | Salut Voyages Warszawa', 'Wycieczki szkolne 1-2 i 3-5 dniowe po Polsce, do Francji, Belgii, Holandii, Szwajcarii i całej Europy, wyjazdy projektowe, Erasmus+ i wyjazdy dla nauczycieli. Program szyty na miarę klasy.', main)
    for k in SZK: strona_kraju(k)
    # dla nauczycieli: wyjazdy w Polsce i za granica
    p = '../../'
    t1 = TEKSTY['dlanauczycieli']
    main = naglowek(p, [f'<a href="{p}{DS}">Dla szkół</a>', '<b>Dla nauczycieli</b>'], 'Wycieczki integracyjne dla nauczycieli', esc(t1[0]), okladka('dlanauczycieli'), 'Nauczyciele na wyjeździe integracyjnym')
    main += sek(tresc(t1[1:]))
    main += sek(glowa('Przykładowe propozycje', 'Wyjazdy w Polsce i za granicą. Na końcu każdej oferty jest plik PDF do pobrania.') + lista_ofert(p, f'{DS}dla-nauczycieli/', NAUCZ_OF, 'dlanauczycieli'), szary=True)
    main += galeria(p, [z['n'] for z in zdj('dlanauczycieli')], 'Wyjazdy dla nauczycieli')
    main += cta(p, 'Zaplanujmy wyjazd dla Waszego grona', 'Napiszcie, ile osób i kiedy - przygotujemy program i wycenę.')
    zapisz(f'{DS}dla-nauczycieli', p, 'dla-szkol', 'Wyjazdy integracyjne dla nauczycieli - Polska i Europa | Salut Voyages', esc(t1[0])[:300], main)
    p2 = '../../../'
    strony_programow(f'{DS}dla-nauczycieli/', p2, [f'<a href="{p2}{DS}">Dla szkół</a>', f'<a href="{p2}{DS}dla-nauczycieli/">Dla nauczycieli</a>'], NAUCZ_OF, 'dlanauczycieli', 'Polska i Europa', 'dla-szkol', (f'{DS}dla-nauczycieli/', 'Wróć: Dla nauczycieli'))
    # stary adres przykladowego programu -> nowy
    nowy = 'https://salutvoyages.pl/dla-szkol/francja/paryz/paryskim-szlakiem/'
    d = os.path.join(B, 'dla-szkol', 'paryskim-szlakiem'); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write('<!doctype html><html lang="pl"><head><meta charset="utf-8"><meta name="robots" content="noindex" data-podglad><title>Paryskim szlakiem</title><meta http-equiv="refresh" content="0; url=../francja/paryz/paryskim-szlakiem/"><link rel="canonical" href="' + nowy + '"></head><body><a href="../francja/paryz/paryskim-szlakiem/">Paryskim szlakiem - program</a></body></html>\n')

strona_szkol2()

# ---------------- podstrony uslug (Oferta, Dla firm, Dla grup, Dla Ciebie) ----------------
def strona_uslugi(slug, akt, crumbs, h1, lead, paras, n, alt, title, desc, sekcje='', gal=None, cta_t=('Napisz, czego oczekujesz', 'Przygotujemy propozycję szytą na miarę i wycenę.')):
    depth = slug.count('/') + 1
    p = '../' * depth
    cr = [c.replace('{p}', p) for c in crumbs]
    main = naglowek(p, cr, h1, esc(lead), n, alt)
    if paras: main += sek(tresc(paras))
    main += sekcje.replace('{p}', p)
    if gal: main += galeria(p, gal, h1)
    main += cta(p, cta_t[0], cta_t[1])
    zapisz(slug, p, akt, title, esc(desc)[:300], main)

M = {z['src']: z['n'] for z in ZS['mice']}
CB = {z['src']: z['n'] for z in ZS['weekend']}
def kafle_proste(items, trzy=False):
    return kafle([kafel('{p}', h, n, t, t, s, i='Zobacz' if h else '') for h, n, t, s in items], trzy)

# --- 2. wyjazdy jezykowe
JEZ = [('Anglia', 'Londyn, Bristol, Brighton, Cambridge, Oxford, Manchester...'), ('Malta', 'Wyjazdy językowe na Maltę'), ('Irlandia i Szkocja', 'Dublin, Cork, Edynburg...'),
       ('Francja', 'Paryż, Lyon, Nicea, Antibes, Cannes, Bordeaux...'), ('Niemcy i Austria', 'Berlin, Frankfurt, Hamburg, Wiedeń...'), ('Hiszpania', 'Barcelona, Madryt, Sewilla, Malaga, Alicante, Walencja, Majorka...'),
       ('Włochy', 'Rzym, Mediolan, Florencja...'), ('Szwajcaria', 'Genewa, Lozanna...'), ('USA', 'Nowy Jork, Los Angeles, San Francisco, Miami...'), ('Japonia', 'Tokio, Osaka...'), ('Chiny', 'Pekin, Szanghaj...'), ('Ameryka Łacińska', 'Peru, Meksyk, Chile, Argentyna, Kuba...')]
JZ = {z['src']: z['n'] for z in ZS['wyjazdy-jezykowe']}
jez_f = {'Francja': JZ.get('paris-eiffel.jpg'), 'Włochy': JZ.get('italia.jpg'), 'Szwajcaria': JZ.get('geneve.jpg'), 'USA': JZ.get('usa.jpg'), 'Japonia': JZ.get('japon.JPG'), 'Ameryka Łacińska': JZ.get('machupicchu.jpg'),
         'Hiszpania': CB.get('Libona-citybreak.jpg') and JZ.get('barcelona.jpg'), 'Anglia': CB.get('Londyn-citybreak.jpg'), 'Niemcy i Austria': CB.get('Berlin-citybreak.jpg'), 'Irlandia i Szkocja': None, 'Malta': None, 'Chiny': JZ.get('chine.JPG')}
sekj = sek(glowa('Kierunki', 'Jesteśmy oficjalnym Partnerem wielu szkół językowych. Kurs dobieramy do wieku, poziomu i celu wyjazdu.') + kafle([kafel('{p}', '', jez_f.get(t), t, t, s, i='') for t, s in JEZ]), szary=True)
tj = TEKSTY['wyjazdy-jezykowe']
strona_uslugi('oferta/wyjazdy-jezykowe', 'oferta', ['<a href="{p}oferta/">Oferta</a>', '<b>Wyjazdy językowe</b>'], 'Wyjazdy językowe', tj[0], [x for x in tj[1:] if not x.startswith('Jesteśmy oficjalnym')], JZ.get('geneve.jpg'), 'Genewa nad Jeziorem Genewskim',
              'Wyjazdy językowe dla dzieci, młodzieży i dorosłych - Anglia, Malta, Francja, Hiszpania | Salut Voyages', tj[0] + ' ' + tj[1], sekj)

# --- 3. kolonie i obozy, wyjazdy 20-30s (+ zimowiska)
ko = {z['src']: z['n'] for z in ZS['kolonie-obozy']}
t20 = TEKSTY['travel20s30s']
sek3 = sek(glowa('Nasze obozy', 'Ostatnie wyjazdy z naszej oferty. Nowe terminy dodajemy w panelu, gdy tylko ruszają zapisy.') + kafle([
    kafel('{p}', '', ko.get('Glamour-euro-trip.jpg'), 'Glamour Euro Trip', 'Glamour Euro Trip', 'Francja, Monako, Włochy. Wiek: 12-17 lat i 18+. Sprzedaż zakończona.', i=''),
    kafel('{p}', '', ko.get('alpejski-trip.jpg'), 'Alpejski Euro Trip', 'Alpejski Euro Trip', 'Szwajcaria, Francja, Włochy. Wiek: 12-17 lat i 18+. Sprzedaż zakończona.', i='')], trzy=True), szary=True, id_='obozy')
sek3 += sek(f'<div class="dwie"><div><h2 class="sek-h" id="zimowiska">Zimowiska i białe szkoły w Polsce i zagranicą</h2>{tresc(TEKSTY["zimowiska"])}</div>{fig("{p}", okladka("zimowiska"), "Grupa na stoku podczas zimowiska", SZ)}</div>')
sek3 += galeria('{p}', [z['n'] for z in zdj('zimowiska')], 'Zimowiska', 'Zimowiska z naszymi grupami', szary=True)
sek3 += sek(f'<div class="dwie"><div><h2 class="sek-h" id="20-30">Wyjazdy dla Młodych 20 & 30s</h2>{tresc(t20)}</div>{fig("{p}", okladka("travel20s30s"), "Wyjazd dla młodych", SZ)}</div>')
strona_uslugi('oferta/kolonie-obozy-wyjazdy-20-30', 'oferta', ['<a href="{p}oferta/">Oferta</a>', '<b>Kolonie i obozy, wyjazdy 20-30s</b>'], 'Kolonie i obozy młodzieżowe, wyjazdy 20-30s', TEKSTY['kolonie-obozy'][0], TEKSTY['kolonie-obozy'][1:], ko.get('Glamour-euro-trip.jpg'), 'Uczestnicy obozu Glamour Euro Trip',
              'Kolonie i obozy młodzieżowe, zimowiska, wyjazdy dla młodych 20 & 30s | Salut Voyages', TEKSTY['kolonie-obozy'][0], sek3)

# --- 4. wycieczki objazdowe i pielgrzymki
PIEL = ['Lisieux-', 'Lourdes-', 'Fatima-']
WG = [('Francja i Korsyka', 'Paryż, Dolina Loary, Normandia, Burgundia, Alzacja, Akwitania, Prowansja, Lazurowe Wybrzeże, Alpy, szlak win i gastronomii...', 'k-objazdowe'),
      ('Szwajcaria', 'Alpejskie perełki, sery i zegarki, czerwony pociąg...', None), ('Włochy', 'Wenecja, Rzym, Mediolan, Liguria, Toskania, Apulia, Sycylia, Sardynia, szlak motoryzacji, makaronu i pizzy...', None),
      ('Bałkany', 'Chorwacja, Słowenia, Czarnogóra, Bośnia i Hercegowina, Albania, Grecja, Macedonia, Rumunia', None), ('Północna Europa', 'Norwegia, Szwecja, Dania, Wielka Brytania, Islandia, fiordy, zorze polarne, wioska Św. Mikołaja, gejzery i wulkany...', None),
      ('Kraje nadbałtyckie', 'Litwa, Łotwa, Estonia, Finlandia', None), ('Holandia i Belgia', 'Amsterdam, Haga, Delft, Brugia, Gandawa, Bruksela, szlak tulipanów, serów i wiatraków...', None),
      ('Europa Środkowa', 'Berlin, Drezno, Lubeka, Brema, Bawaria, Wiedeń, Salzburg, Praga, Budapeszt, Eger, szlak win, katedr i muzyki...', None),
      ('Hiszpania i Portugalia', 'Barcelona, Alicante, Andaluzja, Ibiza, Majorka, Bilbao, Wyspy Kanaryjskie, szlak tańca, win i gastronomii...', None),
      ('Ameryka Łacińska i USA', 'Meksyk, Kostaryka, Panama, Peru, Kolumbia, Chile, Argentyna, Brazylia i Stany Zjednoczone...', None),
      ('Afryka i Ocean Indyjski', 'Maroko, Tunezja, Kenia, Wyspa Zielonego Przylądka, Zanzibar, Madagaskar, Mauritius, Seszele...', None),
      ('Azja i Oceania', 'Japonia, Tajlandia, Indie, Sri Lanka, Chiny, Gruzja, Armenia, Australia, Nowa Zelandia, Tahiti...', None)]
wgf = {'Szwajcaria': okladka('szwajcaria', 2), 'Włochy': okladka('wlochy'), 'Bałkany': okladka('chorwacja'), 'Północna Europa': CB.get('Bergen-citybreak.jpg'), 'Kraje nadbałtyckie': CB.get('Copenhagen-citybreak.jpg') and ZS['wycieczki-szkolne'][7]['n'],
       'Holandia i Belgia': okladka('holandia'), 'Europa Środkowa': CB.get('Praga-citybreak.jpg'), 'Hiszpania i Portugalia': CB.get('Libona-citybreak.jpg'), 'Ameryka Łacińska i USA': JZ.get('machupicchu.jpg'), 'Afryka i Ocean Indyjski': M.get('polynesie.jpg'), 'Azja i Oceania': JZ.get('japon.JPG')}
def sek_pielgrzymki(p_rel, base):
    t = TEKSTY['pielgrzymka']
    return sek(f'<div class="dwie"><div><h2 class="sek-h" id="pielgrzymki">Pielgrzymki</h2>{tresc(t)}</div>{fig("{p}", okladka("normandia", 1), "Mont Saint-Michel w Normandii", SZ)}</div>'
               + f'<h3 class="sek-h" style="margin-top:clamp(36px,4vw,60px)">Przykładowe pielgrzymki</h3>' + lista_ofert('{p}', base, PIEL, 'normandia'))
tw = TEKSTY['wczasy']; tw2 = TEKSTY['wycieczki']; tg = TEKSTY['wyjazdy-dla-grup']; tsen = TEKSTY['dla-seniora']
sek4 = sek(glowa('Wycieczki dla Klientów indywidualnych', tw2[0]) + tresc(tw2[1:]) + f'<div style="margin-top:28px">{akt_lista("{p}", "aktualne-wyjazdy/")}</div>', szary=True, id_='indywidualne')
sek4 += sek(glowa('Wycieczki dla grup zorganizowanych', 'Wyjazdy szyte na miarę, Europa i Świat.', 'grupy') + tresc(tg) + '<div style="margin-top:28px">' + kafle([kafel('{p}', '', wgf.get(t) or n, t, t, s, i='') for t, s, n in WG]) + '</div>')
sek4 += sek(f'<div class="dwie"><div><h2 class="sek-h" id="seniorzy">Dla Seniorów</h2>{tresc(tsen)}</div>{fig("{p}", okladka("dla-seniora"), "Seniorzy na wycieczce", SZ)}</div>', szary=True)
sek4 += sek_pielgrzymki('{p}', 'oferta/wycieczki-objazdowe-i-pielgrzymki/')
strona_uslugi('oferta/wycieczki-objazdowe-i-pielgrzymki', 'oferta', ['<a href="{p}oferta/">Oferta</a>', '<b>Wycieczki objazdowe i pielgrzymki</b>'], 'Wycieczki objazdowe, wczasy i pielgrzymki', tw[0], tw[1:], okladka('wlochy', 1), 'Grupa na wycieczce objazdowej we Włoszech',
              'Wycieczki objazdowe, wyjazdy dla grup, seniorów i pielgrzymki | Salut Voyages', tw[0], sek4, gal=[z['n'] for z in zdj('dla-seniora')])
p2 = '../../../'
strony_programow('oferta/wycieczki-objazdowe-i-pielgrzymki/', p2, [f'<a href="{p2}oferta/">Oferta</a>', f'<a href="{p2}oferta/wycieczki-objazdowe-i-pielgrzymki/">Wycieczki objazdowe i pielgrzymki</a>'], PIEL, 'normandia', 'Francja, Hiszpania, Portugalia', 'oferta', ('oferta/wycieczki-objazdowe-i-pielgrzymki/#pielgrzymki', 'Wróć: Pielgrzymki'))

# --- 5. MICE i wyjazdy firmowe
MICE_K = [('Wyjazdy firmowe', 'Wyjazd firmowy to więcej niż wyjazd. To realna wartość dla zespołu.', 'jeep-11.jpg', 'dla-firm/wyjazdy-firmowe/'),
          ('Incentive', 'Wyjazdy Incentive to motywacja, którą widać w wynikach.', 'Incentive-mice-Hotel.jpg', 'dla-firm/wyjazdy-incentive/'),
          ('Eventy i imprezy firmowe', 'Eventy i imprezy firmowe od team building po uroczyste kolacje z programem atrakcji.', 'eventy-firmowe.jpg', 'dla-firm/team-building-i-integracje/'),
          ('Wyjazdy golfowe', 'Organizujemy wyjazdy golfowe do najlepszych resortów golfowych na świecie.', 'peeble.jpg', 'dla-firm/golf-i-rowery/'),
          ('Wyjazdy rowerowe', 'Podobno świat jest najlepszy, gdy nic nie stoi między nim a Tobą. Tylko wiatr i otwarta droga, a do tego wspólna przygoda.', 'cycling_holiday.jpg', 'dla-firm/golf-i-rowery/'),
          ('Enoturystyka i tasting tour', 'Przepiękne winnice, nieziemskie krajobrazy a do tego wytworne smaki. Nasze szlaki poprowadzą Cię po tajnikach wina i wykwintnej gastronomii.', 'oenotourisme.jpg', 'dla-firm/enoturystyka-i-tasting-tour/'),
          ('Imprezy sportowe', 'Przeżyj z Nami emocje na żywo. Turnieje tenisowe, mecze piłkarskie, F1, to tylko część naszych propozycji.', 'sport-event.jpg', 'dla-firm/imprezy-sportowe/'),
          ('Turystyka przemysłowa', 'Otwieramy dostęp do miejsc, które inspirują biznes i ludzi. Fabryka BMW, Ferrari, palarnia kawy Illy czy produkcja makaronu... Poznaj przemysł od kuchni.', 'factory-automotive.jpeg', 'dla-firm/turystyka-przemyslowa/'),
          ('Luksusowe pociągi', 'Wyrusz z nami w mityczną podróż luksusowymi pociągami - Orient-Express, Transsiberian, Dunaj Express, Belmond Royal Scotsman...', 'orient-express.jpg', 'dla-firm/luksusowe-pociagi-i-rejsy/'),
          ('Rejsy', 'Wybierz się na rejsy, które inspirują i integrują.', 'rejsy.jpg', 'oferta/rejsy/'),
          ('Luksusowe podróże', 'Marzysz o luksusowych podróżach dla Twojej kadry zarządzającej? Pobyt na prywatnej wyspie na Polinezji Francuskiej czy Seszelach... W luksusie nie ma ograniczeń!', 'polynesie.jpg', 'dla-firm/luksusowe-podroze/')]
tm = TEKSTY['mice']
sek5 = sek(glowa('Mice, wyjazdy i imprezy firmowe, turystyka przemysłowa', 'Kliknij, a przejdziesz do opisu.') + kafle([kafel('{p}', h, M.get(f), t, t, s) for t, s, f, h in MICE_K]), szary=True)
strona_uslugi('oferta/mice-i-wyjazdy-firmowe', 'oferta', ['<a href="{p}oferta/">Oferta</a>', '<b>MICE i wyjazdy firmowe</b>'], tm[0], tm[1], tm[2:], M.get('eventy-firmowe.jpg'), 'Sala przygotowana na event firmowy',
              'MICE, wyjazdy firmowe, incentive, eventy i turystyka przemysłowa | Salut Voyages', tm[1], sek5)

# --- 6. wyjazdy SPA, city break
CBK = [('Nicea', 'Rozkoszuj się widokami Francuskiej Riwiery', 'Nicea-citybreak.jpg'), ('Paryż i Disneyland', 'Poczuj magię Paryża', 'Paryz-citybreak.jpg'), ('Amsterdam', 'Ze sztuką w tle', 'Amsterdam-citybreak.jpg'),
       ('Berlin i Poczdam', 'Odkryj Berlin na nowo', 'Berlin-citybreak.jpg'), ('Rzym, Mediolan, Bari...', 'Zanurz się w historii i włoskiej Dolce Vita', 'Rzym-citybreak.jpg'), ('Budapeszt, Praga, Wiedeń', 'Klasyka, której warto doświadczyć', 'Praga-citybreak.jpg'),
       ('Kopenhaga, Malmo...', 'Skandynawski reset', 'Copenhagen-citybreak.jpg'), ('Ryga, Tallin, Bergen, Oslo', 'Poczuj rytm północnej Europy', 'Bergen-citybreak.jpg'), ('Barcelona, Lizbona, Bilbao...', 'Złap słońce i Iberyjski styl', 'Libona-citybreak.jpg'),
       ('Londyn, Dublin, Malta, Cypr...', 'Z angielskim w tle', 'Londyn-citybreak.jpg'), ('Ateny, Istambuł, Dubrownik', 'Szlakiem pereł Południa', 'Athena-citybreak.jpg'), ('Kierunek na życzenie', 'Wybierz swoje wymarzone miejsce a my zajmiemy się resztą', 'citybreak-wymarzone.jpg')]
tu = TEKSTY['uslugi']
SPA_T = [x for x in tu if 'SPA' in x]
sek6 = sek(glowa('City break', 'Wyjazdy indywidualne i dla grup.', 'city-break') + tresc(TEKSTY['weekend']) + '<div style="margin-top:28px">' + kafle([kafel('{p}', '', CB.get(f), t, t, s, i='') for t, s, f in CBK]) + '</div>', szary=True)
strona_uslugi('oferta/wyjazdy-spa-city-break', 'oferta', ['<a href="{p}oferta/">Oferta</a>', '<b>Wyjazdy SPA, city break</b>'], 'Wyjazdy SPA, city break i wyjazdy szyte na miarę', tu[0], tu[1:], CB.get('Paryz-citybreak.jpg'), 'Paryż - city break',
              'Wyjazdy SPA, city break: Paryż, Nicea, Rzym, Wiedeń, Barcelona i inne | Salut Voyages', tu[0], sek6)

# --- 7. hotele, ubezpieczenia i inne (+ rejsy)
HO = {z['src']: z['n'] for z in ZS['hotele']}
PR = {z['src']: z['n'] for z in ZS['park-rozwywki']}
NA = {z['src']: z['n'] for z in ZS['narciarskie']}
IM_ = {z['src']: z['n'] for z in ZS['imprezy']}
POLISY = [('AXA', 'https://polisy.voyager.pl/PolisaOnline/Wybor.aspx?id=CNCCONSULT&U=19'), ('Colonnade', 'https://polisy.voyager.pl/PolisaOnline/Wybor.aspx?id=CNCCONSULT&U=18'),
          ('Europa', 'https://polisy.voyager.pl/PolisaOnline/Wybor.aspx?id=CNCCONSULT&U=9'), ('SIGNAL IDUNA', 'https://polisy.voyager.pl/PolisaOnline/Wybor.aspx?id=CNCCONSULT&U=4')]
pol = '<ul class="pliki">' + ''.join(f'<li><a href="{u}" rel="noopener">Kup polisę online: {t}<span>ONLINE</span></a></li>' for t, u in POLISY) + '</ul>'
def dwie_sek(id_, h2, paras, n, alt, extra='', szary=False):
    return sek(f'<div class="dwie"><div><h2 class="sek-h" id="{id_}">{h2}</h2>{tresc(paras)}{extra}</div>' + (fig('{p}', n, alt, SZ) if n else '<div></div>') + '</div>', szary=szary)
sek7 = dwie_sek('ubezpieczenia', 'Ubezpieczenia turystyczne', TEKSTY['ubezpieczenie'], None, '', f'<div style="margin-top:22px">{pol}</div>', szary=True)
sek7 += dwie_sek('parki', 'Parki rozrywki', TEKSTY['park-rozwywki'], PR.get('Disneyland-paris-hotel.png') or PR.get('Parc_Asterix.png'), 'Disneyland Paris')
sek7 += dwie_sek('narty', 'Narty w Austrii, Francji, Szwajcarii, Włoszech...', TEKSTY['narciarskie'] + ['3 Vallées, Portes du Soleil, Les 2 Alpes, Tignes, Dolomiti Superski, Cervino, Livigno, Bormio, Sella Ronda, SkiWelt, Arlberg, Silvretta, Courchevel, Zermatt...'], NA.get('skiwelt.jpg') or NA.get('nartyinnsbruck.jpg'), 'Narciarze w Alpach', szary=True)
sek7 += dwie_sek('imprezy-sportowe', 'Imprezy sportowe', TEKSTY['imprezy'] + ['Tenis, piłka nożna, golf, Formuła 1, koszykówka, siatkówka.'], M.get('sport-event.jpg'), 'Stadion podczas wydarzenia sportowego')
sek7 += dwie_sek('inne-uslugi', 'Wynajem samochodów, transfery, conciergerie, wedding', tu[1:], M.get('polynesie.jpg'), 'Luksusowy wyjazd', '<p style="margin-top:18px"><a class="btn" href="https://www.discovercars.com/pl?a_aid=salutvoyages" rel="noopener">Wypożyczalnia samochodów</a></p>', szary=True)
sek7 += sek(f'<div class="dwie"><div><h2 class="sek-h" id="rejsy">Rejsy</h2><div class="tresc"><p>Wybierz się na rejsy, które inspirują i integrują.</p></div><a class="btn" href="{{p}}oferta/rejsy/">Rejsy</a></div>{fig("{p}", M.get("rejsy.jpg"), "Statek wycieczkowy", SZ)}</div>')
th = TEKSTY['hotele']
strona_uslugi('oferta/hotele-ubezpieczenia-i-inne', 'oferta', ['<a href="{p}oferta/">Oferta</a>', '<b>Hotele, ubezpieczenia i inne</b>'], 'Rezerwacje hoteli, ubezpieczenia i inne usługi', th[0], [x for x in th[1:] if not x.startswith('Wśród naszych')] + ['Wśród naszych Partnerów hotelarskich m.in.: Accor (Novotel, Mercure, Ibis Styles), Best Western, Louvre Hotels, Meliá, Iberostar, IHG, Radisson, NH, Hyatt, Marriott, Hilton, Wyndham, Leonardo.'],
              HO.get('70368582.jpg'), 'Hotel z basenem',
              'Rezerwacje hoteli, ubezpieczenia turystyczne, parki rozrywki, narty, imprezy sportowe, rejsy | Salut Voyages', th[0], sek7)
strona_uslugi('oferta/rejsy', 'oferta', ['<a href="{p}oferta/">Oferta</a>', '<a href="{p}oferta/hotele-ubezpieczenia-i-inne/">Hotele, ubezpieczenia i inne</a>', '<b>Rejsy</b>'], 'Rejsy', 'Wybierz się na rejsy, które inspirują i integrują.',
              ['Rejsy organizujemy dla grup, firm i osób prywatnych: rejs integracyjny dla zespołu, rejs wycieczkowy po Morzu Śródziemnym czy rejs rzeczny. Napisz, kiedy i z kim chcesz popłynąć, a przygotujemy propozycję.'],
              M.get('rejsy.jpg'), 'Statek wycieczkowy', 'Rejsy dla grup, firm i osób prywatnych | Salut Voyages', 'Rejsy dla grup, firm i osób prywatnych: integracyjne, wycieczkowe i rzeczne.',
              sek(glowa('Rejsy w ofercie dla firm', 'Rejs integracyjny i luksusowe pociągi znajdziesz także w ofercie MICE.') + '<a class="btn" href="{p}oferta/mice-i-wyjazdy-firmowe/">MICE i wyjazdy firmowe</a>', szary=True))

# --- hub Oferta: 7 kategorii
OF_KAT = [('dla-szkol/', 'Wycieczki szkolne, Polska i zagranica', 'Polska, Francja i cała Europa, wyjazdy projektowe, Erasmus+', okladka('paryz', 1)),
          ('oferta/wyjazdy-jezykowe/', 'Wyjazdy językowe', 'Anglia, Malta, Francja, Hiszpania i dalej', JZ.get('geneve.jpg')),
          ('oferta/kolonie-obozy-wyjazdy-20-30/', 'Kolonie i obozy, wyjazdy 20-30s', 'Obozy, zimowiska, wyjazdy dla młodych', ko.get('Glamour-euro-trip.jpg')),
          ('oferta/wycieczki-objazdowe-i-pielgrzymki/', 'Wycieczki objazdowe i pielgrzymki', 'Europa i świat, seniorzy, pielgrzymki', okladka('wlochy', 1)),
          ('oferta/mice-i-wyjazdy-firmowe/', 'MICE i wyjazdy firmowe', 'Incentive, eventy, turystyka przemysłowa', M.get('eventy-firmowe.jpg')),
          ('oferta/wyjazdy-spa-city-break/', 'Wyjazdy SPA, city break', 'Paryż, Nicea, Rzym, Wiedeń i inne', CB.get('Paryz-citybreak.jpg')),
          ('oferta/hotele-ubezpieczenia-i-inne/', 'Hotele, ubezpieczenia i inne', 'Hotele, ubezpieczenia, parki, narty, rejsy', HO.get('70368582.jpg'))]
p = '../'
main = naglowek(p, ['<b>Oferta</b>'], 'Nasza oferta', 'Wszystko, czym się zajmujemy, w jednym miejscu. Kliknij kategorię, a zobaczysz opis, zdjęcia i przykładowe programy.', None, '', btn='')
main += sek(kafle([kafel(p, h, n, t, t, s) for h, t, s, n in OF_KAT] + [kafel(p, 'oferta/rejsy/', M.get('rejsy.jpg'), 'Rejsy', 'Rejsy', 'Rejsy, które inspirują i integrują')]), label='Kategorie oferty')
main += cta(p, 'Nie wiesz, od czego zacząć?', 'Napisz, kto jedzie i co lubicie - zaproponujemy kierunek i program.')
zapisz('oferta', p, 'oferta', 'Oferta biura podróży Salut Voyages: wycieczki szkolne, językowe, obozy, objazdowe, MICE, city break', 'Wycieczki szkolne po Polsce i Europie, wyjazdy językowe, kolonie i obozy, wycieczki objazdowe i pielgrzymki, MICE, wyjazdy SPA i city break, hotele i ubezpieczenia.', main)

# --- Dla firm: hub + podstrony
FIRMA_P = [
 ('team-building-i-integracje', 'Team building i integracje', 'Scenariusze szyte pod zespół, w Polsce i za granicą.', ['Eventy i imprezy firmowe od team building po uroczyste kolacje z programem atrakcji.', 'Od team buildingu po wydarzenie dla kilkuset osób: miejsce, scenariusz, program atrakcji, catering i oprawa. Wy mówicie, jaki ma być efekt, my bierzemy na siebie całą resztę.'], 'eventy-firmowe.jpg', 'Eventy'),
 ('konferencje', 'Konferencje z programem po godzinach', 'Sala, noclegi, transfery i wieczór, który się pamięta.', ['Konferencję przygotowujemy kompleksowo: salę z wyposażeniem, noclegi, transfery, catering i program po godzinach - od kolacji z atrakcjami po zwiedzanie z przewodnikiem.'], 'Incentive-mice-Hotel.jpg', 'Eventy'),
 ('imprezy-sportowe', 'Imprezy sportowe, bilety i hospitality', 'Tenis ATP i WTA, piłka nożna, Formuła 1, golf.', TEKSTY['imprezy'], 'sport-event.jpg', 'Eventy'),
 ('kolacje-i-imprezy-firmowe', 'Kolacje i imprezy firmowe', 'Od kameralnych spotkań po duże przyjęcia, gale i jubileusze.', ['Uroczysta kolacja z programem atrakcji, firmowa Wigilia, jubileusz albo gala. Dobieramy restaurację lub salę, układamy menu i scenariusz wieczoru.', 'Za granicą otwieramy też drzwi do miejsc wyjątkowych: kolacja w restauracji z gwiazdkami Michelin, wieczór w Operze Wiedeńskiej albo kolacja na winnicy.'], 'eventy-firmowe.jpg', 'Eventy'),
 ('wyjazdy-firmowe', 'Wyjazdy firmowe', 'Wyjazd firmowy to więcej niż wyjazd. To realna wartość dla zespołu.', TEKSTY['mice'][1:3], 'jeep-11.jpg', 'Wyjazdy'),
 ('wyjazdy-incentive', 'Wyjazdy incentive', 'Wyjazdy Incentive to motywacja, którą widać w wynikach.', ['Wyjazd motywacyjny to realna wartość dla zespołu. Łączymy program, emocje i dopracowaną logistykę - od wizyt studyjnych w unikalnych obiektach po luksusowe podróże dla kadry zarządzającej.'], 'Incentive-mice-Hotel.jpg', 'Wyjazdy'),
 ('turystyka-przemyslowa', 'Turystyka przemysłowa', 'Fabryka BMW, Ferrari, palarnia kawy Illy czy produkcja makaronu.', ['Otwieramy dostęp do miejsc, które inspirują biznes i ludzi. Fabryka BMW, Ferrari, palarnia kawy Illy czy produkcja makaronu... Poznaj przemysł od kuchni.'], 'factory-automotive.jpeg', 'Wyjazdy'),
 ('golf-i-rowery', 'Wyjazdy golfowe i rowerowe', 'Najlepsze resorty golfowe i trasy rowerowe.', ['Organizujemy wyjazdy golfowe do najlepszych resortów golfowych na świecie.', 'Podobno świat jest najlepszy, gdy nic nie stoi między nim a Tobą. Tylko wiatr i otwarta droga, a do tego wspólna przygoda.'], 'peeble.jpg', 'Wyjazdy'),
 ('enoturystyka-i-tasting-tour', 'Enoturystyka i tasting tour', 'Winnice i kuchnia Francji i Włoch.', ['Przepiękne winnice, nieziemskie krajobrazy a do tego wytworne smaki. Nasze szlaki poprowadzą Cię po tajnikach wina i wykwintnej gastronomii.'], 'oenotourisme.jpg', 'Wyjazdy'),
 ('luksusowe-pociagi-i-rejsy', 'Luksusowe pociągi i rejsy', 'Orient-Express, Royal Scotsman, rejsy integracyjne.', ['Wyrusz z nami w mityczną podróż luksusowymi pociągami - Orient-Express, Transsiberian, Dunaj Express, Belmond Royal Scotsman...', 'Wybierz się na rejsy, które inspirują i integrują.'], 'orient-express.jpg', 'Wyjazdy'),
 ('luksusowe-podroze', 'Luksusowe podróże', 'Prywatna wyspa w Polinezji Francuskiej albo na Seszelach.', ['Marzysz o luksusowych podróżach dla Twojej kadry zarządzającej? Pobyt na prywatnej wyspie na Polinezji Francuskiej czy Seszelach... W luksusie nie ma ograniczeń!'], 'polynesie.jpg', 'Wyjazdy'),
]
for s_, t, ld, ps, f, gr in FIRMA_P:
    reszta = [x for x in ps if x != ld]
    strona_uslugi(f'dla-firm/{s_}', 'dla-firm', ['<a href="{p}dla-firm/">Dla firm</a>', f'<b>{t}</b>'], t, ld, reszta, M.get(f), t,
                  f'{t} - dla firm | Salut Voyages', f'{t}: {ld}', sek(glowa('Zobacz też', 'Pozostałe propozycje dla firm.') + kafle([kafel('{p}', f'dla-firm/{a}/', M.get(ff), tt, tt, '') for a, tt, _, _, ff, _ in FIRMA_P if a != s_][:4]), szary=True),
                  cta_t=('Zaplanujmy wydarzenie dla Waszej firmy', 'Napisz, ile osób, kiedy i jaki ma być cel - wrócimy z pomysłem i wyceną.'))
p = '../'
main = naglowek(p, ['<b>Dla firm</b>'], 'Eventy, imprezy i wyjazdy firmowe', 'Projektujemy i realizujemy eventy, kolacje i wyjazdy incentive dla firm, które oczekują czegoś więcej niż standardu. Każdy projekt tworzymy od podstaw, z myślą o celach i kulturze firmy.', M.get('eventy-firmowe.jpg'), 'Sala przygotowana na event firmowy')
main += sek(glowa('Eventy, kolacje i imprezy firmowe', 'Kliknij, a przejdziesz do opisu.', 'eventy') + kafle([kafel(p, f'dla-firm/{a}/', M.get(f), t, t, ld) for a, t, ld, _, f, g in FIRMA_P if g == 'Eventy']), szary=True)
main += sek(glowa('Wyjazdy firmowe i incentive', 'Wyjazdy, które pracują na Twój biznes.', 'incentive') + kafle([kafel(p, f'dla-firm/{a}/', M.get(f), t, t, ld) for a, t, ld, _, f, g in FIRMA_P if g == 'Wyjazdy'], trzy=False))
main += cta(p, 'Zaplanujmy wyjazd dla Waszego zespołu', 'Napisz, ile osób, kiedy i jaki ma być cel wyjazdu - wrócimy z pomysłem i wyceną.')
zapisz('dla-firm', p, 'dla-firm', 'Eventy, kolacje i wyjazdy firmowe, incentive, MICE | Salut Voyages Warszawa', 'Team building, konferencje, imprezy sportowe, kolacje firmowe, wyjazdy incentive, turystyka przemysłowa, golf, enoturystyka, luksusowe pociągi i podróże.', main)

# --- Dla grup
GRUPY_P = [
 ('sportowe', 'Grupy sportowe', 'Wyjazdy na zawody, turnieje i obozy sportowe, a dla kibiców bilety i całe wyjazdy na wielkie wydarzenia.', ['Wyjazdy na zawody, turnieje i obozy sportowe, a dla kibiców bilety i całe wyjazdy na wielkie wydarzenia: turnieje tenisowe, mecze piłkarskie za granicą, Formułę 1, koszykówkę i siatkówkę.'] + TEKSTY['imprezy'], M.get('sport-event.jpg'), ''),
 ('seniorzy', 'Dla Seniorów', tsen[0], tsen[1:], okladka('dla-seniora'), 'dla-seniora'),
 ('pielgrzymki', 'Pielgrzymki', TEKSTY['pielgrzymka'][0], TEKSTY['pielgrzymka'][1:], okladka('normandia', 1), ''),
 ('znajomi-i-rodziny', 'Znajomi i rodziny', tg[0], tg[1:], okladka('holandia'), 'holandia'),
 ('mlodziez', 'Młodzież', TEKSTY['kolonie-obozy'][0], TEKSTY['kolonie-obozy'][1:], ko.get('Glamour-euro-trip.jpg'), 'zimowiska'),
 ('mlodzi-20-30', 'Wyjazdy dla Młodych 20 & 30s', t20[0], t20[1:], okladka('travel20s30s'), 'travel20s30s'),
]
for s_, t, ld, ps, n, galp in GRUPY_P:
    extra = ''
    if s_ == 'pielgrzymki':
        extra = sek(glowa('Przykładowe pielgrzymki', 'Na końcu każdej oferty jest plik PDF do pobrania.') + lista_ofert('{p}', 'oferta/wycieczki-objazdowe-i-pielgrzymki/', PIEL, 'normandia'), szary=True)
    elif s_ == 'znajomi-i-rodziny':
        extra = sek(glowa('Dokąd jedziemy', 'Wszystkie wyjazdy szyte na miarę.') + kafle([kafel('{p}', '', wgf.get(tt) or nn, tt, tt, ss, i='') for tt, ss, nn in WG]), szary=True)
    elif s_ == 'mlodziez':
        extra = sek(glowa('Zobacz też', '') + kafle([kafel('{p}', 'oferta/kolonie-obozy-wyjazdy-20-30/', ko.get('Glamour-euro-trip.jpg'), 'Kolonie i obozy', 'Kolonie i obozy, zimowiska', ''), kafel('{p}', 'oferta/wyjazdy-jezykowe/', JZ.get('geneve.jpg'), 'Wyjazdy językowe', 'Wyjazdy językowe', '')], trzy=True), szary=True)
    strona_uslugi(f'dla-grup/{s_}', 'dla-grup', ['<a href="{p}dla-grup/">Dla grup</a>', f'<b>{t}</b>'], t, ld, ps, n, t, f'{t} - wyjazdy dla grup | Salut Voyages', ld, extra, gal=[z['n'] for z in zdj(galp)] if galp else None,
                  cta_t=('Zbierzcie grupę, my ułożymy resztę', 'Napisz, ile osób, kiedy i co chcecie zobaczyć - przygotujemy program i wycenę.'))
p = '../'
main = naglowek(p, ['<b>Dla grup</b>'], 'Wyjazdy dla grup', 'Klub sportowy, klub seniora, parafia, paczka znajomych albo cała rodzina. Każda grupa ma inne tempo i inne pytania, dlatego zaczynamy od rozmowy, a dopiero potem powstaje program i wycena.', okladka('holandia'), 'Grupa na wycieczce w Belgii')
main += sek(kafle([kafel(p, f'dla-grup/{a}/', n, t, t, '') for a, t, ld, ps, n, g in GRUPY_P], trzy=True), szary=True, label='Rodzaje grup')
main += cta(p, 'Zbierzcie grupę, my ułożymy resztę', 'Napisz, ile osób, kiedy i co chcecie zobaczyć - przygotujemy program i wycenę.')
zapisz('dla-grup', p, 'dla-grup', 'Wyjazdy dla grup: sportowe, seniorzy, pielgrzymki, znajomi, młodzież | Salut Voyages', 'Wyjazdy dla grup sportowych, seniorów i UTW, pielgrzymki, wyjazdy dla znajomych i rodzin, młodzieży oraz młodych 20 & 30s.', main)

# --- Dla Ciebie
CIEBIE_P = [
 ('wyjazdy-spa', 'Wyjazdy SPA', 'Luksusowy wyjazd SPA za granicą albo kilka dni w polskim uzdrowisku z tężniami i zabiegami.', tu, HO.get('70368582.jpg'), None),
 ('city-break', 'City break', TEKSTY['weekend'][0], TEKSTY['weekend'][1:], CB.get('Paryz-citybreak.jpg'), 'cb'),
 ('imprezy-sportowe', 'Imprezy sportowe', TEKSTY['imprezy'][0], TEKSTY['imprezy'][1:], M.get('sport-event.jpg'), None),
 ('wyjazdy-kulinarne', 'Wyjazdy kulinarne', 'Warsztaty kulinarne we Włoszech, kolacja w restauracji z gwiazdkami Michelin, targi i lokalne produkty prosto od rolników.', ['Podróż, którą się smakuje: warsztaty kulinarne we Włoszech i Francji, rezerwacje stolików w restauracjach z gwiazdkami Michelin, szlaki serów, oliwy, makaronu i pizzy.'], M.get('oenotourisme.jpg'), None),
 ('enoturystyka', 'Enoturystyka', 'Przepiękne winnice, nieziemskie krajobrazy a do tego wytworne smaki.', ['Nasze szlaki poprowadzą Cię po tajnikach wina i wykwintnej gastronomii - od Burgundii i Alzacji po Istrię.'], okladka('alzacja', 1), None),
 ('rezerwacje-hoteli', 'Rezerwacje hoteli', th[0], [x for x in th[1:] if not x.startswith('Wśród naszych')], HO.get('13913383.jpg'), None),
 ('parki-rozrywki', 'Parki rozrywki', TEKSTY['park-rozwywki'][0], TEKSTY['park-rozwywki'][1:], PR.get('Disneyland-paris-hotel.png'), None),
]
for s_, t, ld, ps, n, k in CIEBIE_P:
    extra = sek(kafle([kafel('{p}', '', CB.get(f), tt, tt, ss, i='') for tt, ss, f in CBK]), szary=True) if k == 'cb' else ''
    strona_uslugi(f'dla-ciebie/{s_}', 'dla-ciebie', ['<a href="{p}dla-ciebie/">Dla Ciebie</a>', f'<b>{t}</b>'], t, ld, [x for x in ps if x != ld], n, t, f'{t} | Salut Voyages', ld, extra,
                  cta_t=('Gdzie chcesz pojechać?', 'Napisz, dokąd i kiedy - przygotujemy propozycję szytą na miarę.'))
p = '../'
main = naglowek(p, ['<b>Dla Ciebie</b>'], 'Wyjazdy dla Ciebie', 'Nie musisz być grupą, żeby jechać z nami. Weekend w mieście, SPA, mecz albo winnica - powiedz, czego oczekujesz, a my zajmiemy się resztą.', CB.get('Nicea-citybreak.jpg'), 'Nicea - city break')
main += sek(kafle([kafel(p, f'dla-ciebie/{a}/', n, t, t, '') for a, t, ld, ps, n, k in CIEBIE_P]), szary=True, label='Wyjazdy dla Ciebie')
main += cta(p, 'Gdzie chcesz pojechać?', 'Napisz, dokąd i kiedy - przygotujemy propozycję szytą na miarę.')
zapisz('dla-ciebie', p, 'dla-ciebie', 'Wyjazdy SPA, city break, imprezy sportowe, enoturystyka, hotele | Salut Voyages', 'Wyjazdy dla Ciebie: SPA, city break, imprezy sportowe, wyjazdy kulinarne, enoturystyka, rezerwacje hoteli i parki rozrywki.', main)

# ---------------- aktualne wyjazdy: teksty z obecnej strony + rezerwacja ----------------
def akt_strona(o, T, ix, gal, zgl, miejsca, heineken=False):
    p2 = '../../'
    intro, zakw, dni, kol, trans, cena, zaw, opl, nie, sam, form = ix
    def ps(a, b): return ''.join(f'<p>{esc(x)}</p>' for x in T[a:b])
    dzien_html = ''
    for a, b in dni:
        t0 = T[a]
        m = re.match(r'(\d+) dzień - (.*)', t0)
        n_, rest = (m.group(1), m.group(2)) if m else ('', t0)
        if n_ == '8' and o['slug'] == 'istria-trio': n_ = '7'
        body = f'<p>{esc(rest)}</p>' + ''.join(f'<p>{esc(x)}</p>' for x in T[a + 1:b])
        dzien_html += f'<li data-n="{n_}"><div>{body}</div></li>'
    galh = '<div class="ofgal" data-grupa>' + ''.join(f'<a href="{p2}{DUZE(n)}" data-lb="{p2}{DUZE(n)}">{img(p2, n, f"{o["kr"]} - zdjęcie {i + 1}", "(max-width:640px) 100vw, 40vw" if i == 0 else "(max-width:640px) 84vw, 20vw", lazy=i > 0, extra="" if i else " fetchpriority=\"high\"")}</a>' for i, n in enumerate(gal[:3])) + '</div>'
    fk = ''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in o['fakty'])
    form_html = ''.join(f'<p>{esc(x)}</p>' for x in T[form[0]:form[1]])
    main = f'''<section class="ph bez" aria-labelledby="h1"><div class="wrap"><div>{okr(p2, f'<a href="{p2}aktualne-wyjazdy/">Aktualne wyjazdy</a>', f'<b>{o["kr"]}</b>')}<h1 id="h1">{esc(T[0])}</h1><p class="lead">{esc(T[1])}</p></div></div></section>
<section class="sek" aria-label="Program wyjazdu"><div class="wrap">{galh}<div class="ofg"><div>
<div class="blok-p">{ps(*intro)}</div>
<h2>Zakwaterowanie i wyżywienie</h2><div class="blok-p">{ps(*zakw)}</div>
<h2>Program</h2><ol class="dni">{dzien_html}</ol><p class="uwaga">{esc(T[kol])}</p>
<h2>Transport i cena</h2><div class="blok-p">{ps(*trans)}<p><b>{esc(T[cena])}</b></p>{ps(zaw, zaw + 1)}{ps(opl, opl + 1)}{ps(nie, nie + 1)}<h3>{esc(T[sam])}</h3>{ps(sam + 1, sam + 2)}</div>
<h2>Formalności</h2><div class="blok-p">{form_html}</div>
<div class="pobierz"><a href="https://salutvoyages.pl/pdf/{zgl}.pdf" rel="noopener">Pobierz ofertę w PDF (umowa zgłoszeniowa) <span>PDF</span></a><a href="https://salutvoyages.pl/pdf/{zgl}.docx" rel="noopener">Umowa zgłoszeniowa do wypełnienia <span>DOC</span></a><a href="https://salutvoyages.pl/pdf/warunki_uczestnictwa.pdf" rel="noopener">Warunki uczestnictwa <span>PDF</span></a></div>
</div><aside class="fakt-o ramka" aria-label="Najważniejsze informacje"><h3>W skrócie</h3><dl>{fk}</dl><a class="btn" href="{p2}aktualne-wyjazdy/{o["slug"]}/rezerwacja/">Zarezerwuj</a><a class="btn jas" href="tel:+48512454040">Zadzwoń: 512 45 40 40</a></aside></div></div></section>'''
    main += galeria(p2, gal[3:], o['kr'], 'Zdjęcia', szary=True)
    main += cta(p2, 'Jedziesz z nami?', 'Zarezerwuj miejsce przez formularz albo zadzwoń: 512 45 40 40. Odpowiadamy osobiście.', btn='Zapytaj o wyjazd')
    zapisz(f'aktualne-wyjazdy/{o["slug"]}', p2, 'aktualne-wyjazdy', f'{o["kr"]} {o["te"]} - program i cena | Salut Voyages', esc(f'{T[0]}. Termin {o["te"]}, cena {o["cena"]}.')[:300], main)
    rezerwacja(o, miejsca, heineken, zgl)

def rezerwacja(o, miejsca, heineken, zgl):
    p3 = '../../../'
    msc = ''.join(f'<option>{m}</option>' for m in miejsca)
    hk = '<label><input type="checkbox" name="heineken"> Opcja Heineken Experience + rejs (+ 50 euro, tylko osoby pełnoletnie)</label>' if heineken else ''
    main = f'''<section class="ph bez" aria-labelledby="h1"><div class="wrap"><div>{okr(p3, f'<a href="{p3}aktualne-wyjazdy/">Aktualne wyjazdy</a>', f'<a href="{p3}aktualne-wyjazdy/{o["slug"]}/">{o["kr"]}</a>', '<b>Rezerwacja</b>')}<h1 id="h1">Rezerwacja: {esc(o["t"])}</h1><p class="lead">Wypełnij formularz, a rezerwacja trafi mailem do biura. Potwierdzimy ją telefonicznie lub mailowo i prześlemy umowę zgłoszeniową. Rezerwacja jest wiążąca po wpłacie 1 raty.</p></div></div></section>
<section class="sek szary" aria-label="Formularz rezerwacji"><div class="wrap">
<form class="rez" id="rez" novalidate data-wyjazd="{esc(o["t"])} ({o["te"]})">
<fieldset><legend>Wyjazd</legend><dl class="podsum"><dt>Wyjazd</dt><dd>{esc(o["t"])}</dd><dt>Termin</dt><dd>{o["te"]}</dd><dt>Cena</dt><dd>{o["cena"]} za osobę</dd><dt>Symbol</dt><dd>{o["sym"]}</dd></dl></fieldset>
<fieldset><legend>Osoba zgłaszająca</legend><div class="pola">
<div><label for="r-i">Imię</label><input id="r-i" name="imie" autocomplete="given-name" required></div>
<div><label for="r-n">Nazwisko</label><input id="r-n" name="nazwisko" autocomplete="family-name" required></div>
<div><label for="r-e">E-mail</label><input id="r-e" name="email" type="email" autocomplete="email" required></div>
<div><label for="r-t">Telefon</label><input id="r-t" name="tel" type="tel" autocomplete="tel" required></div>
<div class="cale"><label for="r-a">Adres (ulica i numer)</label><input id="r-a" name="adres" autocomplete="street-address" required></div>
<div><label for="r-k">Kod pocztowy</label><input id="r-k" name="kod" autocomplete="postal-code" inputmode="numeric" required></div>
<div><label for="r-m">Miejscowość</label><input id="r-m" name="miasto" autocomplete="address-level2" required></div>
</div></fieldset>
<fieldset><legend>Uczestnicy</legend><div id="ucz-lista">
<div class="ucz"><h3>Uczestnik 1</h3><div class="pola trzy"><div><label for="u1-i">Imię</label><input id="u1-i" name="u1_imie" required></div><div><label for="u1-n">Nazwisko</label><input id="u1-n" name="u1_nazwisko" required></div><div><label for="u1-d">Data urodzenia</label><input id="u1-d" name="u1_data" type="date" required></div></div></div>
</div><button type="button" class="btn jas dodaj" id="ucz-dodaj">Dodaj uczestnika</button>
<p class="info">Dane uczestników są potrzebne do umowy i ubezpieczenia.</p></fieldset>
<fieldset><legend>Wyjazd i zakwaterowanie</legend><div class="pola">
<div><label for="r-ms">Miejsce wsiadania</label><select id="r-ms" name="miejsce">{msc}</select></div>
<div><label for="r-pk">Zakwaterowanie</label><select id="r-pk" name="pokoj"><option>Pokój z osobą towarzyszącą z rezerwacji</option><option>Dokwaterowanie do innej osoby tej samej płci</option><option>Opcja SINGLE - pokój 1-osobowy (+200 euro)</option></select></div>
</div><div class="opc">
<label><input type="checkbox" name="dodatkowe_miejsce"> Chcę dokupić dodatkowe miejsce w autokarze (2 fotele obok siebie, cena u Organizatora)</label>{hk}
<label><input type="checkbox" name="rezygnacja"> Proszę o informację o ubezpieczeniu od rezygnacji (polisę można też kupić online w zakładce <a href="{p3}oferta/hotele-ubezpieczenia-i-inne/#ubezpieczenia">Ubezpieczenia</a>)</label>
</div><div class="pola" style="margin-top:12px"><div class="cale"><label for="r-uw">Uwagi (opcjonalnie)</label><textarea id="r-uw" name="uwagi" placeholder="np. dieta, preferencje co do rat, inne miejsce wsiadania"></textarea></div></div></fieldset>
<fieldset><legend>Zgody</legend>
<label class="zg"><input type="checkbox" name="regulamin" required> <span>Akceptuję regulamin oraz warunki rezerwacji (<a href="https://salutvoyages.pl/pdf/warunki_uczestnictwa.pdf" rel="noopener">warunki uczestnictwa</a>).</span></label>
<label class="zg"><input type="checkbox" name="rodo" required> <span>Zapoznałem/-am się z <a href="{p3}polityka-prywatnosci/">polityką prywatności</a> oraz wyrażam zgodę na przetwarzanie danych osobowych w celu realizacji rezerwacji.</span></label>
<button class="btn" type="submit" style="margin-top:14px">Wyślij rezerwację</button>
<p class="ok" id="rez-msg" hidden>Dziękujemy. To podgląd strony - na gotowej stronie rezerwacja trafi mailem na info@salutvoyages.pl, a na Twój adres przyjdzie potwierdzenie.</p>
</fieldset></form></div></section>'''
    zapisz(f'aktualne-wyjazdy/{o["slug"]}/rezerwacja', p3, 'aktualne-wyjazdy', f'Rezerwacja: {o["kr"]} {o["te"]} | Salut Voyages', f'Formularz rezerwacji wyjazdu {o["t"]}, termin {o["te"]}.', main)

HOL = {z['src']: z['n'] for z in ZS['holandia-majowka2027']}
IST = {z['src']: z['n'] for z in ZS['Istria.2027']}
hol_gal = [HOL[k] for k in ['Amsterdam210435635.jpeg', 'holandia-keukenhof.jpg', 'Amsterdam-citybreak.jpeg', 'keukenhof-park.jpg', 'amsterdam-1643644_1280.jpg', 'heinekenexper.jpg', 'Amsterdam.png'] if k in HOL] + [n for k, n in HOL.items() if k.startswith(('137139944', '375881871', '102455412', 'AdobeStock'))]
ist_gal = [IST[k] for k in ['Croatiaxez.jpg', 'Croatia6eyx.jpg', 'Croatia_52.jpg', 'degustacja.jpg', 'triest_5.jpg', 'kawa.jpg'] if k in IST] + [n for k, n in IST.items() if k.startswith('Croatia') and n not in ()]
ist_gal = list(dict.fromkeys(ist_gal)); hol_gal = list(dict.fromkeys(hol_gal))
TH = TEKSTY['holandia-majowka2027']; TI = TEKSTY['Istria.2027']
AKT[0]['fakty'] = [('Termin', '30.04-03.05.2027'), ('Transport', 'autokar'), ('Wyżywienie', '3 śniadania'), ('Zakwaterowanie', '3 noclegi, hotele 3*'), ('Symbol oferty', 'maj27/Hol'), ('Cena', '2 390 zł')]
AKT[1]['fakty'] = [('Termin', '08-14.05.2027 (7 dni)'), ('Transport', 'autokar'), ('Wyżywienie', '6 śniadań, 4 obiadokolacje'), ('Zakwaterowanie', '6 noclegów'), ('Symbol oferty', 'maj27/IstriaTrio'), ('Cena', '3 290 zł')]
AKT[0]['o'] = 'Keukenhof, Kinderdijk, Amsterdam i Gouda - wycieczka autokarowa bez nocnych przejazdów.'
AKT[1]['o'] = 'Chorwacja + Słowenia + Włochy - 7 dni, komfortowo, bez nocnych przejazdów.'
akt_strona(AKT[0], TH, ((2, 6), (6, 9), [(9, 10), (10, 17), (17, 22), (22, 23)], 23, (24, 27), 27, 28, 29, 30, 31, (33, 46)), hol_gal, 'zgloszeniowa-holandia-2027',
           ['Warszawa', 'okolice Strykowa (bez dopłaty)', 'okolice Poznania (bez dopłaty)', 'Inne miasto - ustalimy indywidualnie'], heineken=True)
akt_strona(AKT[1], TI, ((2, 9), (9, 13), [(13, 14), (14, 16), (16, 17), (17, 20), (20, 22), (22, 23), (23, 24)], 24, (25, 28), 28, 29, 30, 31, 32, (34, 49)), ist_gal, 'zgloszeniowa-istria-trio',
           ['Warszawa', 'okolice Strykowa (bez dopłaty)', 'Piotrków Trybunalski (bez dopłaty)', 'Częstochowa (bez dopłaty)', 'Gliwice (bez dopłaty)', 'Żory (bez dopłaty)', 'Inne miasto - ustalimy indywidualnie'])
p = '../'
main = ph(p, ['<b>Aktualne wyjazdy</b>'], 'Aktualne wyjazdy', TEKSTY['wycieczki'][0], None, '', btn='')
main += f'<section class="sek" aria-label="Lista wyjazdów"><div class="wrap">{tresc(TEKSTY["wycieczki"][1:])}<div style="margin-top:32px">{akt_lista(p, "aktualne-wyjazdy/")}</div></div></section>'
main += cta(p, 'Szukasz innego terminu?', 'Napisz, dokąd chcesz jechać - ułożymy wyjazd dla Ciebie albo Twojej grupy.')
zapisz('aktualne-wyjazdy', p, 'aktualne-wyjazdy', 'Aktualne wyjazdy: majówka w Holandii, Istria, Menton | Salut Voyages', 'Wyjazdy z terminem: Holenderska majówka 30.04-03.05.2027 (2 390 zł) i Perełki Istrii 08-14.05.2027 (3 290 zł), autokarem bez nocnych przejazdów.', main)

# ---------------- kontakt: Aneta + konto ----------------
p = '../'
main = f'''<section class="ph bez" aria-labelledby="h1"><div class="wrap"><div>{okr(p, '<b>Kontakt</b>')}<h1 id="h1">Kontakt</h1><p class="lead">Najszybciej złapiecie nas pod telefonem komórkowym. Odbieramy osobiście - właściciele biura, nie infolinia.</p></div></div></section>
<section class="sek" aria-label="Dane kontaktowe"><div class="wrap kon2"><div>
<ul class="dane" style="margin-top:0">
<li class="wyr"><span>Aneta</span><a href="tel:+48512454040">512 45 40 40</a></li>
<li><span>Wilfried</span><a href="tel:+48663764362">663 764 362</a></li>
<li><span>Biuro</span><a href="tel:+48226143302">22 614 33 02</a></li>
<li><span>E-mail</span><a href="mailto:info@salutvoyages.pl">info@salutvoyages.pl</a></li>
<li><span>Adres</span><div>ul. Zbożowa 13, 03-253 Warszawa</div></li>
<li><span>Godziny</span><div>pon.-pt. 9:00-16:00</div></li>
<li class="konto"><span>Konto</span><div>mBank: 95 1140 2004 0000 3702 4407 3687<br><small style="font-weight:500;color:var(--mut)">Salut Voyages, w tytule symbol wyjazdu oraz imię i nazwisko uczestnika</small></div></li>
<li><span>Facebook</span><a href="https://www.facebook.com/salut.voyages" rel="noopener">facebook.com/salut.voyages</a></li>
</ul>
<div class="ramka"><h3>Wolisz napisać?</h3><p>Zaznacz kilka rzeczy o wyjeździe - kto jedzie, dokąd i kiedy - a zapytanie złoży się samo.</p><a class="btn" href="{p}zapytaj/">Zapytaj o wyjazd</a></div>
</div>
<div class="mapa"><iframe src="https://www.google.com/maps?q=Salut+Voyages,+Zbo%C5%BCowa+13,+03-253+Warszawa&amp;output=embed" title="Mapa dojazdu: ul. Zbożowa 13, Warszawa" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</div></section>'''
zapisz('kontakt', p, 'kontakt', 'Kontakt - Salut Voyages, Aneta 512 45 40 40, ul. Zbożowa 13, Warszawa', 'Biuro podróży Salut Voyages: Aneta 512 45 40 40, Wilfried 663 764 362, biuro 22 614 33 02, info@salutvoyages.pl, ul. Zbożowa 13, 03-253 Warszawa.', main)

# zapytaj o wyjazd (planer z nowa kolejnoscia: Polska, Francja)
main = f'<section class="ph bez" aria-label="Nagłówek" style="padding-bottom:0"><div class="wrap"><div>{okr(p, "<b>Zapytaj o wyjazd</b>")}</div></div></section>' + planer(p, 'Zapytaj o wyjazd: uszyj go z nami', 'h1', szary=False)
zapisz('zapytaj', p, 'zapytaj', 'Zapytaj o wyjazd - Salut Voyages', 'Zapytanie o wyjazd dla klasy, firmy, grupy albo dla siebie: zaznacz kto jedzie, dokąd i kiedy, a przygotujemy program i wycenę.', main)
