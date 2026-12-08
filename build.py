import json,pathlib,html
ROOT=pathlib.Path(__file__).parent;OUT=ROOT/'docs';all_projects=json.loads((ROOT/'projects.json').read_text());projects=[p for p in all_projects if not p.get('hidden',False)];esc=html.escape
A=lambda f:'/assets/'+f
favicon="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='white'/%3E%3Ctext x='9' y='48' font-family='Georgia' font-size='46' fill='%23bc461d'%3Ef%3C/text%3E%3C/svg%3E"
def head(title,desc):return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)} — Folco Soffietti</title><meta name="description" content="{esc(desc,quote=True)}"><meta name="theme-color" content="#ffffff"><link rel="icon" href="{favicon}"><link rel="stylesheet" href="/style.css"><script src="/site.js" defer></script></head><body><a class="skip" href="#main">Skip to content</a><header class="site-header"><a class="brand" href="/" aria-label="Folco Soffietti, home">Folco<span> S.</span></a><p class="header-note">Design, research & the making of things</p><nav class="top-nav" aria-label="Main navigation"><a href="/#work">Work</a><a href="/illustration/">Illustration</a><a href="https://fsoff.github.io/portfolio-new/work/sculpture/">Sculpture</a><a href="/#about">About</a><a href="/#research">Research</a><a href="/#contact">Contact</a></nav></header>'''
def cursor():return '''<div class="hand-cursor" aria-hidden="true"><img class="open" src="/assets/hand-open.webp" alt=""><img class="closed" src="/assets/hand-closed.webp" alt=""><span></span></div>'''
def foot():return '''<footer class="contact wrap" id="contact"><div class="contact-top"><p class="eyebrow">Have something in mind?</p><img class="contact-hand" src="/assets/hand-open.webp" alt="" loading="lazy"></div><h2 class="reveal">Let’s make<br><em>something matter.</em></h2><div class="contact-links"><a class="email" href="mailto:folco.soffietti@gmail.com" data-cursor="Say hello">folco.soffietti@gmail.com</a><a class="linkedin-link" href="https://www.linkedin.com/in/folco-soffietti/" target="_blank" rel="noopener noreferrer" aria-label="Folco Soffietti on LinkedIn (opens in a new tab)" title="LinkedIn" data-cursor="LinkedIn"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="30" height="30" aria-hidden="true" focusable="false"><path fill="currentColor" d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.049c.476-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 1 1 0-4.124 2.062 2.062 0 0 1 0 4.124zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0z"/></svg></a></div><div class="contact-bottom"><span>© Folco Soffietti · Design & art</span><span>We can talk in English, italiano or français.</span><a href="#" class="text-link">Back to top ↑</a></div></footer>'''+cursor()+'''</body></html>'''
def url(p):return '/work/'+p['slug']+'/'
def row(p):return f'''<a class="project-row" href="{url(p)}" data-image="{A(p['cover'])}" data-title="{esc(p.get('short',p['title']),quote=True)}" data-kind="{esc(p['kind'],quote=True)}" data-dark="{str(p.get('dark',False)).lower()}" data-cursor="View work"><img class="mobile-project-image" src="{A(p['cover'])}" alt="{esc(p['title'])}" loading="lazy"><div><h3>{esc(p.get('short',p['title']))}</h3><small>{esc(p['kind'])}</small></div></a>'''
home=head('Design & art','An artisan’s approach to information design, illustration and sculpture. The portfolio of Folco Soffietti.')+'''<main id="main"><section class="hero wrap"><h1 class="name reveal">Folco <span class="surname">Soffietti</span></h1><div class="hero-main"><div class="hero-copy"><h2 class="reveal">A narrative <em>artisan.</em></h2></div><nav class="orbit" aria-label="Explore my practice"><div class="landscape-drag" tabindex="0" role="group" aria-label="Move the landscape with the arrow keys. Press Home to reset." data-cursor="Grab"><img class="orbit-image" src="/assets/landscape.webp" alt="My hand-drawn landscape, with a path connecting the surrounding buildings" fetchpriority="high" draggable="false"></div><a class="o1" href="#information"><span>01 / MAKING SENSE</span>Information<br>Design</a><a class="o2" href="/illustration/"><span>02 / TELLING STORIES</span>Creative<br>Design</a><a class="o3" href="https://fsoff.github.io/portfolio-new/work/sculpture/"><span>03 / KEEPING CURIOUS</span>Personal<br>practice</a></nav><div class="landscape-controls"><span>Pick up the landscape and move it.</span><button type="button" data-reset-landscape>Reset position ↺</button></div></div><div class="hero-foot"><span>RESEARCH INFORMS. HANDS EXPLORE.</span><a class="down" href="#about">SCROLL TO EXPLORE <i aria-hidden="true">↓</i></a></div></section><section class="about wrap" id="about"><p class="eyebrow">A way of working</p><div class="about-text"><p class="statement reveal">Different tools.<br>The same attention to <em>what matters.</em></p><div class="about-detail"><p>I think of myself as a narrative artisan. Whether creating a diagram, a digital interface, a graphic novel or a sculpture, the medium follows the questions and the story they trigger.</p><p>My research experience at Università Iuav di Venezia shapes an approach grounded in careful observation, clear communication and a willingness to experiment.</p></div></div></section><section class="wrap" id="work"><div class="work-heading"><h2 class="reveal">Selected <em>work.</em></h2><p class="eyebrow">Three connected practices / 01—03</p></div><div class="work-layout"><aside class="shared-view" aria-label="Project preview"><a href="/work/medigreen/" id="preview-link" data-cursor="View work"><div class="image-stage"><img src="/assets/posters-02.webp" alt="MEDIGREEN campaign poster" class="active"><img alt=""></div></a><div class="image-caption"><span id="preview-title">MEDIGREEN</span><span id="preview-kind">Visual identity</span></div></aside><div class="chapters">'''
sections=[('information','01','Information Design','Making complex subjects legible and appealing is what motivates my work in information design, data visualisation and visual identities across science, marine sustainability and European projects.','doodle-01.webp'),('creative','02','Creative Design','There is always a story behind. Illustration and comics are great media for bringing scientific and technological subjects closer, through characters, images and a little imagination.','fish.webp'),('personal','03','Personal practice','Making to learn and find balance. Sculpture is an ongoing exploration of material, gesture and form, with room for uncertainty and the pleasure of working by hand. A medium that can be integrated into communication when needed.','posture-study.webp')]
for id,num,title,desc,doodle in sections:
 home+=f'<section class="chapter" id="{id}"><p class="chapter-num">({num})</p><h2 class="reveal">{title}</h2><p class="desc">{desc}</p><div class="project-list">'+''.join(row(p) for p in projects if p['category']==title)+f'</div><div class="sketch-box sketch-{id}" aria-hidden="true"><img class="chapter-doodle" src="{A(doodle)}" alt="" loading="lazy"></div></section>'
for chapter,route,label in [('creative','illustration','Illustration, comics & drawings'),('personal','work/sculpture','Sculpture')]:
 marker=f'<div class="sketch-box sketch-{chapter}"'
 home=home.replace(marker,f'<a class="collection-link" href="/{route}/">Explore {label}</a>'+marker)
home+='''</div></div></section><section class="playground" aria-labelledby="gallery-title"><div class="playground-title wrap"><div><p class="eyebrow">A few things from the workbench</p><h2 class="reveal" id="gallery-title">Follow your <em>curiosity.</em></h2></div><div class="gallery-controls"><span class="small">Explore</span><button data-gallery-prev aria-label="Previous artworks">←</button><button data-gallery-next aria-label="Next artworks">→</button></div></div><div class="drag-gallery" tabindex="0" role="region" aria-label="Draggable artwork gallery. Use arrow keys or the previous and next buttons." data-cursor="Grab"><div class="gallery-track">'''
items=[('la-lettura','la-lettura-01.webp','Il disco non si ferma più','Comics'),('tortelli-spaziali','tortelli-spaziali.webp','Eternal Spatial Tortelli','Comics'),('plastissea','plastissea-17.webp','An underwater story','Illustration'),('sketchbook','doodle-10.webp','Notes in the margins','Drawing'),('medigreen','posters-06.webp','Many uses, one sea','Communication'),('sculpture','diana-4.webp','Learning to look','Sculpture'),('eureka','eureka-01.webp','Eureka','Comics'),('zine','zine-01.webp','Unpublished zine','Comics'),('mediterranean-in-numbers','numbers-02.webp','Making scale visible','Data'),('sketchbook','doodle-06.webp','A place on paper','Sketchbook')]
for slug,img,title,kind in items:home+=f'<a class="gallery-item" href="/work/{slug}/" data-cursor="Grab / open" draggable="false"><figure><img src="{A(img)}" alt="{esc(title)}" loading="lazy" draggable="false"><figcaption>{title}<span>{kind}</span></figcaption></figure></a>'
home+='</div></div><p class="gallery-hint wrap">Drag to explore, use the arrows, or open a work to take a closer look.</p></section>'
research=json.loads((ROOT/'publications.json').read_text())
home+=f'''<section class="research wrap" id="research" aria-labelledby="research-title"><div class="research-heading"><p class="eyebrow">Research / Selected publications</p><h2 class="reveal" id="research-title">Questions into<br><em>knowledge.</em></h2><a class="research-orcid" href="{esc(research['orcid'],quote=True)}">Full publication list on ORCID</a></div><ol class="publication-list">'''
for pub in research['publications']:
 home+=f'''<li class="publication"><span class="publication-year">{esc(pub['year'])}</span><div><h3><a href="{esc(pub['url'],quote=True)}">{esc(pub['title'])}</a></h3><p class="publication-authors">{esc(pub['authors'])}</p><p class="publication-venue">{esc(pub['venue'])}</p></div></li>'''
home+='</ol></section></main>'+foot();(OUT/'index.html').write_text(home)
for n,p in enumerate(projects):
 category_id=next(s[0] for s in sections if s[2]==p['category'])
 category_url={'Creative Design':'/illustration/','Personal practice':'/#personal'}.get(p['category'],'/#'+category_id)
 category_label={'Creative Design':'Illustration, comics & drawings','Personal practice':'Sculpture'}.get(p['category'],p['category'])
 content=head(p['title'],p['description'])+f'''<main id="main"><section class="project-head wrap"><div class="breadcrumb"><a href="{category_url}">← {esc(category_label)}</a><span>{n+1:02d} / {len(projects):02d}</span></div><h1 class="reveal">{esc(p['title'])}</h1><div class="project-intro"><dl class="project-meta"><div><dt>Practice</dt><dd>{esc(p['kind'])}</dd></div></dl><div><p class="project-description reveal">{esc(p['description'])}</p><p class="project-note">{esc(p['note'])}</p>'''

 if 'credit' in p:
  content+=f'<a class="project-action" href="{esc(p["credit"]["url"],quote=True)}">{esc(p["credit"]["label"])}</a>'
 content+='</div></div></section><section class="project-gallery wrap" aria-label="Project images">'
 if p['slug']=='aquaculture':
  content += '<div class="embedded-project wide"><iframe src="https://fsoff.github.io/Aquaculture-fr/" title="Filière Aquacole: explore the stages of the aquaculture sector" loading="eager" referrerpolicy="strict-origin-when-cross-origin"></iframe></div>'
 if p['slug']=='sculpture':
  content += '<div class="model-section wide"><h2>Resting Diana <em>(Maria)</em></h2><div class="model-viewer" data-model-viewer data-model="diana.obj" data-model-title="Resting Diana" data-cursor="Rotate" tabindex="0" role="group" aria-label="Interactive sculpture. Use arrow keys to rotate and plus or minus to zoom."><img class="model-fallback" src="/assets/diana-4.webp" alt="Resting Diana, static view"><p class="model-status" role="status">Loading the sculpture…</p></div><div class="model-controls"><button data-model-left aria-label="Rotate sculpture left">← Rotate</button><button data-model-right aria-label="Rotate sculpture right">Rotate →</button><button data-model-zoom-in aria-label="Zoom in">+</button><button data-model-zoom-out aria-label="Zoom out">−</button><button data-model-reset>Reset view ↺</button></div><p class="viewer-hint">Drag to turn. Scroll or pinch to zoom. You can also use the buttons or keyboard.</p></div><script type="module" src="/sculpture.js"></script>'
 if p['slug']=='sculpture':
  content+='<div class="model-section wide"><h2 id="clay-study">A study in clay</h2><div class="model-viewer" data-model-viewer data-model="statuette-textured.glb" data-model-title="A study in clay" data-cursor="Rotate" tabindex="0" role="group" aria-label="Interactive clay sculpture. Use arrow keys to rotate, plus or minus to zoom, and Home to reset."><img class="model-fallback" src="/assets/clay-study-3.webp" alt="Clay sculpture, static studio view"><p class="model-status" role="status">Loading the sculpture…</p></div><div class="model-controls"><button data-model-left>Rotate left</button><button data-model-right>Rotate right</button><button data-model-zoom-in>Zoom in</button><button data-model-zoom-out>Zoom out</button><button data-model-reset>Reset view</button></div><p class="viewer-hint">Drag to turn. Pinch or scroll to zoom. Buttons and keyboard controls are also available.</p></div>'
 if p['slug']=='sculpture':
  content+=f'<p class="wide">{esc(p["studioCredit"])}</p>'
  frames=[A(f'turntable-{i:02d}.webp') for i in range(1,17) if i != 12]
  content+=f'''<div class="turntable-section wide"><div class="turntable" data-turntable data-frames='{json.dumps(frames)}' data-cursor="Turn" tabindex="0" role="group" aria-label="Photographic sculpture turntable. Drag horizontally or use the arrow keys."><img src="{frames[0]}" alt="Clay sculpture, view 1 of {len(frames)}" draggable="false"></div><div class="turntable-controls"><button data-turn-prev aria-label="Previous sculpture view">←</button><label>Turn the sculpture<input type="range" min="0" max="{len(frames)-1}" value="0" step="1" data-turn-range aria-label="Sculpture viewing angle"></label><button data-turn-next aria-label="Next sculpture view">→</button><span data-turn-count role="status">01 / {len(frames)}</span></div><p class="viewer-hint">Drag horizontally to move through {len(frames)} studio photographs.</p></div>'''

 if 'stories' in p:
  content+='<div class="story-mosaic wide">'
  for story in p['stories']:
   content+=f'<article class="story-tile"><a class="story-cover" href="{esc(story["url"],quote=True)}" target="_blank" rel="noopener noreferrer" aria-label="Open {esc(story["title"],quote=True)} (new tab)" data-cursor="Explore"><img src="{A(story["cover"])}" alt="Original cover of {esc(story["title"],quote=True)}" loading="lazy"></a><div class="story-copy"><p class="eyebrow">StoryMap · {esc(story["language"])}</p><h2><a href="{esc(story["url"],quote=True)}" target="_blank" rel="noopener noreferrer">{esc(story["title"])}</a></h2><p>{esc(story["description"])}</p><a class="collection-link" href="{esc(story["url"],quote=True)}" target="_blank" rel="noopener noreferrer">Explore the StoryMap <span class="story-new-tab">(new tab)</span></a></div></article>'
  content+='</div>'
 if 'sections' in p:
  content+='<nav class="project-section-nav wide" aria-label="Explore this project">'+''.join(f'<a href="#{esc(part["id"],quote=True)}">{esc(part["title"])}</a>' for part in p['sections'])+'</nav>'
  for part in p['sections']:
   content+=f'<section class="project-series wide" id="{esc(part["id"],quote=True)}"><header><h2>{esc(part["title"])}</h2><p>{esc(part["description"])}</p>'
   if 'link' in part:content+=f'<a class="project-action" href="{esc(part["link"]["url"],quote=True)}">{esc(part["link"]["label"])}</a>'
   content+='</header><div class="series-images">'
   for item in part['images']:
    file,cap=item[:2];cl=item[2] if len(item)>2 else ''
    content+=f'<figure class="{cl}"><button class="image-open" aria-label="Enlarge: {esc(cap,quote=True)}" data-cursor="Enlarge"><img src="{A(file)}" alt="{esc(cap,quote=True)}" loading="lazy"></button><figcaption>{esc(cap)}</figcaption></figure>'
   content+='</div></section>'
 if 'carousel' in p:
  slides=p['carousel']
  content+=f'<section class="art-carousel wide" data-art-carousel aria-label="Music-course illustrations" aria-roledescription="carousel"><div class="art-carousel-toolbar"><button type="button" data-art-prev>Previous</button><span data-art-count role="status" aria-live="polite">1 / {len(slides)}</span><button type="button" data-art-next>Next</button></div><div class="art-carousel-track" tabindex="0" aria-label="Illustrations. Swipe or use the arrow keys.">'
  for i,(file,cap) in enumerate(slides):
   content+=f'<figure class="art-slide" role="group" aria-roledescription="slide" aria-label="{i+1} of {len(slides)}"><button class="image-open" aria-label="Enlarge: {esc(cap,quote=True)}" data-cursor="Enlarge"><img src="{A(file)}" alt="{esc(cap,quote=True)}" loading="{"eager" if i==0 else "lazy"}"></button><figcaption>{esc(cap)}</figcaption></figure>'
  content+='</div><p class="reader-help">Swipe, use the buttons or the left and right arrow keys. Select an illustration to enlarge it.</p></section>'
 if p['slug']=='sketchbook':
  content+='<h2 class="project-group-heading wide">Illustration</h2>'
  for file,cap,cl in p.get('illustrations',[]):
   content+=f'<figure class="{cl}"><button class="image-open" aria-label="Enlarge: {esc(cap,quote=True)}" data-cursor="Enlarge"><img src="{A(file)}" alt="{esc(cap,quote=True)}" loading="eager"></button><figcaption>{esc(cap)}</figcaption></figure>'
  content+='<h2 class="project-group-heading wide">Animation</h2>'
 videos=p.get('videos',[])
 if 'video' in p:videos=[{'file':p['video'],'poster':'film-poster.webp','caption':p.get('videoCaption','Drawing in motion.'),'title':'Drawing in motion'}]+videos
 for video in videos:
  content+=f'''<figure class="wide"><video class="project-video" controls playsinline preload="none" poster="{A(video['poster'])}" aria-label="{esc(video['title'],quote=True)}"><source src="{A(video['file'])}" type="video/mp4">Your browser does not support video. <a href="{A(video['file'])}">Open the film</a>.</video><figcaption>{esc(video['caption'])}</figcaption></figure>'''
 if p['slug']=='sketchbook':content+='<h2 class="project-group-heading wide">Sketches</h2>'
 for i,item in enumerate(p['images']):
  file,cap=item[:2];cl=item[2] if len(item)>2 else ''
  content+=f'<figure class="{cl}"><button class="image-open" aria-label="Enlarge: {esc(cap,quote=True)}" data-cursor="Enlarge"><img src="{A(file)}" alt="{esc(cap,quote=True)}" loading="{"eager" if i==0 else "lazy"}"></button><figcaption>{esc(cap)}</figcaption></figure>'
 if 'reader'in p:
  r=p['reader'];pages=[A(f'{r["prefix"]}-{i:02d}.webp') for i in range(1,r['count']+1)]
  content+=f'''<div class="reader" data-reader data-pages='{json.dumps(pages)}' data-title="{esc(p['title'],quote=True)}" tabindex="0" aria-label="{esc(r['title'])}"><h2 style="font-size:40px;margin:35px 0 25px">{esc(r['title'])}</h2><div class="reader-toolbar"><button data-prev aria-label="Previous page">← Previous</button><span class="reader-progress" role="status" aria-live="polite">01 / {r['count']}</span><button data-next aria-label="Next page">Next →</button></div><img src="{pages[0]}" alt="{esc(p['title'])}, page 1" loading="lazy"><p class="reader-help">Use the buttons or the left and right arrow keys to turn the pages.</p></div>'''
 group=[item for item in projects if item['category']==p['category']]
 np=group[(group.index(p)+1)%len(group)]
 if len(group)==1:np={'category':'All work','title':'Explore the portfolio','slug':''}
 content+=f'</section><section class="next-project wrap"><p class="eyebrow">Keep exploring / {esc(np["category"])}</p><a href="{url(np) if np["slug"] else "/#work"}">{esc(np["title"])}</a></section></main><dialog class="lightbox" aria-label="Enlarged artwork"><button class="close-lightbox" autofocus>Close ×</button><img alt=""><p class="lightbox-caption"></p></dialog>'+foot()
 folder=OUT/'work'/p['slug'];folder.mkdir(parents=True,exist_ok=True);(folder/'index.html').write_text(content)
(OUT/'404.html').write_text(head('Page not found','Return to the portfolio of Folco Soffietti.')+'<main class="notfound" id="main"><p class="eyebrow">404</p><h1>A loose page.</h1><p>This page could not be found.</p><a class="project-action" href="/">Return to the portfolio →</a></main>'+foot())
print('Built home,',len(projects),'project pages and 404.')

# Preserve hidden project records while withdrawing their published readers.
for p in all_projects:
 if p.get('hidden',False):
  folder=OUT/'work'/p['slug'];folder.mkdir(parents=True,exist_ok=True)
  (folder/'index.html').write_text(head('Work temporarily unavailable','Explore more illustration and comics by Folco Soffietti.')+'<main class="notfound" id="main"><p class="eyebrow">From the workbench</p><h1>This work is taking a pause.</h1><a class="project-action" href="/illustration/">Explore illustration, comics & drawings →</a></main>'+foot())

# Dedicated, shareable portfolios reuse the existing project content.
collections=[('illustration','Illustration, comics & drawings','Illustration, comics<br>& <em>drawings.</em>','Creative Design',sections[1][3])]
for route,title,heading,category,intro in collections:
 selected=[p for p in projects if p['category']==category]
 page=head(title,intro)+f'''<main id="main"><section class="collection-head wrap"><a class="text-link" href="/">← Full portfolio</a><p class="eyebrow">Folco Soffietti / {esc(title)}</p><h1 class="reveal">{heading}</h1><div class="collection-intro"><p>{esc(intro)}</p><a class="collection-link" href="#selected">Explore the work ↓</a></div></section><section class="collection-works wrap" id="selected" aria-label="Selected {esc(title,quote=True)}">'''
 for i,project in enumerate(selected):
  label=project.get('short',project['title'])
  page+=f'''<article class="collection-work"><a class="collection-art{' collection-art-dark' if project.get('dark') else ''}" href="{url(project)}" data-cursor="View work"><img src="{A(project['cover'])}" alt="{esc(label,quote=True)}" loading="{'eager' if i==0 else 'lazy'}"></a><div class="collection-copy"><p class="eyebrow">{i+1:02d} / {esc(project['kind'])}</p><h2 class="reveal"><a href="{url(project)}">{esc(label)}</a></h2><p>{esc(project['description'])}</p><a class="collection-link" href="{url(project)}">{'Read the zine' if project['slug']=='zine' else 'Explore the work'}</a></div></article>'''
 page+='</section></main>'+foot()
 folder=OUT/route;folder.mkdir(parents=True,exist_ok=True);(folder/'index.html').write_text(page)

# Keep the old short URL working while opening the requested sculpture page directly.
folder=OUT/'sculpture';folder.mkdir(parents=True,exist_ok=True)
(folder/'index.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="refresh" content="0;url=https://fsoff.github.io/portfolio-new/work/sculpture/"><title>Sculpture — Folco Soffietti</title></head><body><h1>Sculpture</h1><p><a href="https://fsoff.github.io/portfolio-new/work/sculpture/">Open the sculpture portfolio</a></p></body></html>')

# Preserve old links while maintaining one sculpture page.
folder=OUT/'work'/'clay-study';folder.mkdir(parents=True,exist_ok=True)
(folder/'index.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="refresh" content="0;url=../sculpture/#clay-study"><title>Sculpture — Folco Soffietti</title></head><body><h1>Sculpture</h1><p><a href="../sculpture/#clay-study">Open the sculpture portfolio</a></p></body></html>')

# Keep assets and navigation portable for GitHub Pages project repositories.
import re
for page in OUT.rglob('*.html'):
 depth=len(page.relative_to(OUT).parts)-1
 prefix='../'*depth if depth else './'
 text=page.read_text()
 text=re.sub(r'(["\'])/(?!/)',lambda m:m.group(1)+prefix,text)
 page.write_text(text)
