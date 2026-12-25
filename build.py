from pathlib import Path
import json, html
ROOT=Path(__file__).resolve().parent
songs=json.loads((ROOT/'data/songs.json').read_text())
e=lambda s: html.escape(str(s),quote=True)
def url(s,p=''): return f'{p}songs/{s["id"]}.html'
def shell(title,desc,body,p=''):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)} | The Burning Chord</title><meta name="description" content="{e(desc)}"><meta name="theme-color" content="#fdfbf7"><link rel="icon" type="image/webp" href="{p}assets/burning-chord-symbol.webp"><link rel="stylesheet" href="{p}assets/style.css"><script defer src="{p}assets/site.js"></script></head>
<body><header class="top"><div class="wrap"><a class="brand" href="{p}index.html"><img class="brand-symbol" src="{p}assets/burning-chord-symbol.webp" alt="" width="64" height="64">THE BURNING CHORD</a><nav class="nav" aria-label="Main navigation"><a href="{p}index.html#stories">Collections</a><a href="{p}explore.html">Explore songs</a><a href="{p}index.html#about">About</a><a href="https://www.youtube.com/@theburningchord" target="_blank" rel="noopener">YouTube ↗</a></nav></div></header>{body}
<footer class="footer"><div class="wrap"><span>The Burning Chord · Biblical Proportions</span><span>Scripture quotations: <a href="https://ebible.org/engwebp/copyright.htm" target="_blank" rel="noopener">World English Bible Updated (WEB)</a> · Public domain.</span></div></footer></body></html>'''
def art(s,p='',hero=False):
    if s.get('image'): return f'<div class="art"><img src="{p}assets/{e(s["image"])}" alt="{e(s["art"])}" {"fetchpriority=high" if hero else "loading=lazy"}></div>'
    return f'<div class="art text-art" style="--accent:{e(s["color"])}"><span class="ref">{e(s["scripture"])}</span><span class="stroke"></span><span class="excerpt">“{e(s["quote"])}”</span></div>'
albums=json.loads((ROOT/'data/albums.json').read_text())
recordings=json.loads((ROOT/'data/recordings.json').read_text())
album_by={a['id']:a for a in albums}
def album_url(a,p=''): return f'{p}albums/{a["id"]}.html'
def album_name(s): return album_by[s['album']]['title']
def card(s,p=''):
    query=' '.join([s['title'],s['subtitle'],s['scripture'],s['theme'],s['story'],s['book'],*s['characters'],album_name(s)]).lower()
    return f'<a class="card" href="{url(s,p)}" data-song="{e(query)}" data-album="{e(s["album"])}" data-testament="{e(s["testament"])}" data-theme="{e(s["theme"])}" data-book="{e(s["book"])}" data-characters="{e("|".join(s["characters"]))}" data-order="{s["bible_order"]}">{art(s,p)}<div class="meta">{e(s["scripture"])}</div><h3>{e(s["title"])}</h3><p class="subtitle">{e(s["subtitle"])}</p><span class="album-label">{e(album_name(s))}</span></a>'
def recording_card(s):
    title=s['title']+(' (original)' if s['title']=='Grace Upon Grace' else '')
    return f'<a class="card recording-card" href="{e(s["youtube"])}" target="_blank" rel="noopener" data-song="{e((title+" "+album_name(s)).lower())}" data-album="{s["album"]}" data-testament="" data-theme="" data-book="" data-characters="" data-order="9999"><div class="recording-mark" aria-hidden="true">♪</div><h3>{e(title)}</h3><span class="album-label">{e(album_name(s))}</span><span class="textlink">Listen on YouTube ↗</span></a>'
def collection_card(a,p=''):
    cover=f'<img src="{p}assets/{e(a["cover"])}" alt="" loading="lazy">' if a.get('cover') else f'<div class="collection-type"><span>{e(a["short"])}</span></div>'
    return f'<a class="collection-card" href="{album_url(a,p)}" style="--accent:{e(a["accent"])}"><div class="collection-cover">{cover}</div><div class="meta">{e(a["status"])}</div><h3>{e(a["title"])}</h3><p class="subtitle">{e(a["subtitle"])}</p></a>'
main=[s for s in songs if not s.get('concept')]
ordered=sorted(main,key=lambda s:not bool(s.get('image')))
concepts=[s for s in songs if s.get('concept')]
featured=[next(x for x in songs if x['id']==i) for i in ('cana-afterparty','joppa-detour','lets-build-a-boat','fair-among-women')]
home_gallery=''.join(f'<a href="{url(s)}#narrative"><img src="assets/{e(s["narrative_image"])}" alt="{e(s["narrative_alt"])}" loading="lazy"><h3>{e(s["title"])} <span class="note">· {e(s["scripture"])}</span></h3></a>' for s in featured)
home=f'''<main><div class="wrap"><section class="hero"><div><div class="eyebrow">An illustrated musical companion to the Bible</div><h1>Biblical<br>Proportions<small>Vol. I</small></h1><p>Ancient stories told through folk-rock, watercolour and Scripture.</p><div class="actions"><a class="button" href="{album_url(albums[0])}">Explore Vol. I</a><a class="button secondary" href="explore.html">Browse all songs</a></div></div><div class="hero-art"><a href="songs/joppa-detour.html"><img src="assets/jonah.webp" alt="A sweeping wave becomes the great fish" fetchpriority="high"></a></div></section>
<section class="section rule" id="stories"><div class="section-head"><h2>Collections</h2><a class="textlink" href="explore.html">All songs →</a></div><div class="collection-grid">{''.join(collection_card(a) for a in albums)}</div></section>
<section class="section rule" id="illustrated"><div class="section-head"><h2>Illustrated stories</h2><a class="textlink" href="{album_url(albums[0])}#illustrated">View all illustrated stories →</a></div><div class="narrative-gallery">{home_gallery}</div></section>
<section class="section rule" id="music"><div class="section-head"><h2>Listen</h2></div><div class="actions"><a class="button" href="https://www.youtube.com/@theburningchord" target="_blank" rel="noopener">YouTube ↗</a><a class="button secondary" href="{album_url(album_by['worship-devotion'])}">Existing music</a></div></section>
<section class="section rule" id="about"><div class="artist-intro"><img class="artist-symbol" src="assets/burning-chord-symbol.webp" alt="The Burning Chord flamebound lyre" width="1254" height="1254" loading="lazy"><div><h2>Faithful to the story.<br>Free in its expression.</h2><p>Biblical Proportions is a companion to Scripture through AI-assisted music, art and biblical stories.</p></div></div></section></div></main>'''
(ROOT/'index.html').write_text(shell('Biblical Proportions','An illustrated musical companion to the Bible by The Burning Chord.',home),encoding='utf-8')
def select(id,label,options):
    return f'<label class="filter-label" for="{id}">{label}<select id="{id}"><option value="">All</option>'+''.join(f'<option value="{e(v)}">{e(t)}</option>' for v,t in options)+'</select></label>'
def vals(key): return [(v,v) for v in sorted({s[key] for s in songs})]
characters=sorted({v for s in songs for v in s['characters']})
filters=''.join([select('album','Collection',[(a['id'],a['title']) for a in albums if any(s['album']==a['id'] for s in songs+recordings)]),select('testament','Testament',vals('testament')),select('book','Bible book',vals('book')),select('characters','Character',[(v,v) for v in characters]),select('theme','Theme',vals('theme'))])
catalogue=f'''<main class="wrap"><section class="page-heading"><h1>Explore all songs</h1></section><div class="tools catalogue-tools"><label class="filter-label search-label" for="search">Search<input id="search" type="search" placeholder="Song, story, Scripture…"></label>{filters}<label class="filter-label" for="sort">Order<select id="sort"><option value="collection">Collection order</option><option value="bible">Bible book order</option><option value="title">Song title</option></select></label><button id="clear-filters" class="button secondary" type="button">Reset</button></div><p class="count" id="count" aria-live="polite">{len(songs)+len(recordings)} songs</p><div class="cards" id="catalogue">{''.join(card(s) for s in ordered+concepts)}{''.join(recording_card(s) for s in recordings)}</div><p id="no-results" hidden>No matching songs.</p><div class="section"></div></main>'''
(ROOT/'explore.html').write_text(shell('Explore all songs','Browse songs by biblical book, theme, character or collection.',catalogue),encoding='utf-8')
(ROOT/'albums').mkdir(exist_ok=True)
for a in albums:
    tracks=[s for s in songs if s['album']==a['id']]
    recs=[s for s in recordings if s['album']==a['id']]
    items=''.join(card(s,'../') for s in sorted(tracks,key=lambda s:not bool(s.get('image'))))
    if recs:
        items=''.join(recording_card(s) for s in recs)
    cover=f'<img class="album-hero-art" src="../assets/{e(a["cover"])}" alt="" fetchpriority="high">' if a.get('cover') else ''
    links=''
    if a.get('spotify'): links+=f'<a class="button" href="{e(a["spotify"])}" target="_blank" rel="noopener">Spotify ↗</a>'
    if a.get('youtube'): links+=f'<a class="button secondary" href="{e(a["youtube"])}" target="_blank" rel="noopener">YouTube ↗</a>'
    listing=f'<section class="section rule"><div class="section-head"><h2>{"Songs" if a["id"]!="sketchbook" else "Song concepts"}</h2></div><div class="cards">{items}</div></section>' if items else '<section class="section rule"><p>Tracklist to be announced.</p></section>'
    storylinks=''.join(f'<a href="{url(s,"../")}#narrative"><img src="../assets/{e(s["narrative_image"])}" alt="{e(s["narrative_alt"])}" loading="lazy"><h3>{e(s["title"])}</h3></a>' for s in tracks if s.get('narrative_image'))
    gallery=f'<section class="section rule" id="illustrated"><h2>Illustrated stories</h2><div class="narrative-gallery">{storylinks}</div></section>' if storylinks else ''
    body=f'''<main class="wrap" style="--accent:{e(a['accent'])}"><a class="back" href="../index.html#stories">← Collections</a><section class="album-head {'with-art' if cover else ''}"><div><div class="eyebrow">{e(a['status'])}</div><h1>{e(a['title'])}</h1><p class="subtitle">{e(a['subtitle'])}</p><div class="actions">{links}<a class="button secondary" href="../explore.html?album={e(a['id'])}">Explore this collection</a></div></div>{cover}</section>{listing}{gallery}</main>'''
    if not items: body=body.replace(f'<a class="button secondary" href="../explore.html?album={e(a["id"])}">Explore this collection</a>','')
    (ROOT/'albums'/f'{a["id"]}.html').write_text(shell(a['title'],a['subtitle'],body,'../'),encoding='utf-8')
books={'SNG':'Song of Solomon','GEN':'Genesis','EXO':'Exodus','JHN':'John','MAT':'Matthew','DAN':'Daniel','JOS':'Joshua','JON':'Jonah','EZK':'Ezekiel','1SA':'1 Samuel','JDG':'Judges'}
for i,s in enumerate(songs):
    p='../'
    chapters=''.join(f'<li><a href="https://ebible.org/engwebp/{c}.htm" target="_blank" rel="noopener">{books[c[:3]]} {int(c[3:])} ↗</a></li>' for c in s['chapters'])
    frames=''.join(f'<li>{e(b)}</li>' for b in s.get('beats',[]))
    narrative=f'<section class="section rule" id="narrative"><h2>Illustrated story</h2><img class="story-image" src="../assets/{e(s["narrative_image"])}" alt="{e(s["narrative_alt"])}" loading="lazy"><ol class="story-beats">{frames}</ol></section>' if s.get('narrative_image') else ''
    musiclink=f'<a class="button secondary" href="{e(s["youtube"])}" target="_blank" rel="noopener">{e(s["youtube_label"])} ↗</a>' if s.get('youtube') else ''
    if s.get('spotify'): musiclink+=f'<a class="button" href="{e(s["spotify"])}" target="_blank" rel="noopener">Listen on Spotify ↗</a>'
    if s.get('release_youtube'): musiclink+=f'<a class="button secondary" href="{e(s["release_youtube"])}" target="_blank" rel="noopener">Watch on YouTube ↗</a>'
    lyrics=f'<h3>Lyrics</h3><p style="white-space:pre-wrap">{e(s["lyrics"])}</p>' if s.get('lyrics') else ''
    prev=f'<a href="{songs[i-1]["id"]}.html">← {e(songs[i-1]["title"])}</a>' if i else '<a href="../explore.html">← All songs</a>'
    nxt=f'<a href="{songs[i+1]["id"]}.html">{e(songs[i+1]["title"])} →</a>' if i<len(songs)-1 else '<a href="../explore.html">All songs →</a>'
    note=f'<p class="note">{e(s["title_note"])}</p>' if s.get('title_note') else ''
    status='Song concept' if s.get('concept') else album_name(s)
    hero_art=art(s,p,True) if s.get('image') else ''
    hero_class='song-hero' if hero_art else 'song-hero no-art'
    listen_section=f'<h3>Listen</h3>{musiclink}' if musiclink else ''
    body=f'''<main class="wrap" style="--accent:{e(s['color'])}"><a class="back" href="../explore.html">← All songs</a><section class="{hero_class}"><div><div class="eyebrow"><a href="{album_url(album_by[s['album']],p)}">{e(status)}</a> · {e(s['testament'])}</div><h1>{e(s['title'])}</h1><p class="subtitle">{e(s['subtitle'])}</p>{note}<blockquote class="quote">“{e(s['quote'])}”<cite>{e(s['verse'])} · WEB Updated</cite></blockquote><div class="actions"><a class="button" href="#scripture">Read the Scripture ↓</a></div></div>{hero_art}</section><section class="song-body rule"><div><h2>The biblical story</h2><p>{e(s['story'])}</p><h3>The deeper meaning</h3><p>{e(s['meaning'])}</p><h3>Creative interpretation</h3><p>{e(s['interpretation'])}</p>{lyrics}</div><aside class="aside" id="scripture"><h2>Explore Scripture</h2><p>{e(s['scripture'])}</p><ul class="chapters">{chapters}</ul>{listen_section}<div class="share"><button id="copy-link">Copy page link</button></div></aside></section>{narrative}<div class="next-prev">{prev}{nxt}</div></main>'''
    (ROOT/'songs'/f'{s["id"]}.html').write_text(shell(s['title'],s['subtitle']+' — '+s['scripture'],body,p),encoding='utf-8')
