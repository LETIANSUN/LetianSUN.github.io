"""Generate both languages and CV pages from content/cv.json; no frontend dependencies."""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'content/cv.json').read_text())
LABELS = {
 'en': {'about':'About','research':'Research','publications':'Publications','experience':'Experience','cv':'CV','contact':'Contact','menu':'Menu','download':'Download CV','viewcv':'Full CV','email':'Email','education':'Education','projects':'Selected projects','projecthint':'From system building to learning-based decisions.','interests':'Research interests','interesthint':'Learning, perception, and decisions on physical systems.','selected':'Selected work','pubhint':'Publications in robotics, learning, and autonomous systems.','internship':'Industry experience','awards':'Honors & skills','awardhint':'Selected awards and technical background.','current':'Current','lab':'Research group','focus':'Focus','focusvalue':'Robot learning & autonomy','portrait':'Letian Sun','photocaption':'Letian Sun · 孙乐天','more':'Project details','connect':'Get in touch','connecttext':'For conversations about robot learning, manipulation, or autonomous systems, feel free to email me.','updated':'Updated','print':'Print this CV','cvtitle':'Curriculum vitae','cvsubtitle':'Education, research, and engineering experience.','allawards':'Additional honors','research_exp':'Research & projects','skills':'Skills','home':'Home','rights':'Letian Sun. Built and maintained independently.','skip':'Skip to main content','downloadzh':'中文 CV','downloaden':'English CV','otherprojects':'Additional projects'},
 'zh': {'about':'关于','research':'研究','publications':'论文','experience':'经历','cv':'简历','contact':'联系','menu':'菜单','download':'下载简历','viewcv':'完整履历','email':'邮箱','education':'教育背景','projects':'精选项目','projecthint':'从系统搭建到学习驱动的决策。','interests':'研究兴趣','interesthint':'面向真实机器人系统的学习、感知与决策。','selected':'研究成果','pubhint':'机器人、学习与自主系统方向的论文。','internship':'实习经历','awards':'荣誉与技能','awardhint':'代表性奖项与技术背景。','current':'当前','lab':'研究团队','focus':'研究方向','focusvalue':'机器人学习与自主系统','portrait':'孙乐天','photocaption':'孙乐天 · Letian Sun','more':'项目详情','connect':'联系我','connecttext':'欢迎就机器人学习、操作与自主系统交流，请通过邮箱联系。','updated':'更新于','print':'打印简历','cvtitle':'个人简历','cvsubtitle':'教育、科研与工程实践经历。','allawards':'其他荣誉','research_exp':'科研与项目','skills':'技能','home':'主页','rights':'孙乐天。独立设计与维护。','skip':'跳转到正文','downloadzh':'中文简历','downloaden':'英文简历','otherprojects':'其他项目'}
}

def esc(value): return html.escape(str(value), quote=True)
def tr(value, lang): return value[lang] if isinstance(value, dict) else value
def txt(value, lang): return esc(tr(value, lang))
def list_html(values): return '<ul class="clean-list">' + ''.join(f'<li>{esc(v)}</li>' for v in values) + '</ul>'
def header(lang, cv=False):
    labels = LABELS[lang]; home = '/zh/' if lang == 'zh' else '/'
    links = ''.join(f'<a href="{home}#{key}">{labels[key]}</a>' for key in ['about','research','publications','experience'])
    current = '中文' if lang == 'zh' else 'EN'; alternate = 'EN' if lang == 'zh' else '中文'
    altpath = ('/cv/' if cv else '/') if lang == 'zh' else ('/zh/cv/' if cv else '/zh/')
    cvpath = home + 'cv/'
    return f'''<a class="skip" href="#main">{labels['skip']}</a>
    <header class="site-header"><div class="wrap header-inner">
    <a class="brand" href="{home}" aria-label="{labels['home']}"><span class="monogram" aria-hidden="true">LS</span><span>Letian Sun</span></a>
    <nav id="main-nav" class="main-nav" aria-label="{'主导航' if lang == 'zh' else 'Main navigation'}">{links}<a href="{cvpath}">{labels['cv']}</a></nav>
    <div class="header-actions"><div class="lang" aria-label="Language"><span aria-current="true">{current}</span><span class="divider" aria-hidden="true">/</span><a data-language href="{altpath}" lang="{'en' if lang=='zh' else 'zh-Hans'}" hreflang="{'en' if lang=='zh' else 'zh-Hans'}">{alternate}</a></div><button class="menu-toggle" aria-expanded="false" aria-controls="main-nav">{labels['menu']}</button></div>
    </div></header>'''

def footer(lang):
    l = LABELS[lang]
    return f'''<footer class="site-footer"><div class="wrap"><span>© 2026 {l['rights']}</span><span>{l['updated']} {DATA['updated']} · <a href="{DATA['github']}/LetianSUN.github.io">GitHub</a></span></div></footer>'''

def page(lang, body, cv=False, title=None):
    title = title or (('Curriculum vitae | ' if cv else '') + 'Letian Sun · 孙乐天')
    path = ('/zh/cv/' if cv else '/zh/') if lang == 'zh' else ('/cv/' if cv else '/')
    enpath = '/cv/' if cv else '/'; zhpath = '/zh/cv/' if cv else '/zh/'
    description = tr(DATA['intro'], lang)
    schema = {'@context':'https://schema.org','@type':'Person','name':'Letian Sun','alternateName':'孙乐天','url':DATA['site'],'image':DATA['site']+'/assets/portrait.jpg','jobTitle':'MPhil Researcher','affiliation':{'@type':'CollegeOrUniversity','name':'The University of Hong Kong'},'sameAs':[DATA['github']]}
    return f'''<!doctype html>
<html lang="{'zh-Hans' if lang == 'zh' else 'en'}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(description)}"><meta name="theme-color" content="#142638">
<link rel="canonical" href="{DATA['site']}{path}"><link rel="alternate" hreflang="en" href="{DATA['site']}{enpath}"><link rel="alternate" hreflang="zh-Hans" href="{DATA['site']}{zhpath}"><link rel="alternate" hreflang="x-default" href="{DATA['site']}{enpath}">
<meta property="og:type" content="profile"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(description)}"><meta property="og:url" content="{DATA['site']}{path}"><meta property="og:image" content="{DATA['site']}/assets/portrait.jpg">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/site.css"><script src="/assets/site.js" defer></script><script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script>
</head><body>{header(lang,cv)}{body}{footer(lang)}</body></html>'''

ICONS = {
 'learning':'<rect x="9" y="9" width="22" height="22" rx="5"/><path d="M15 0v9m10-9v9M15 31v9m10-9v9M0 15h9m-9 10h9m22-10h9m-9 10h9"/><circle cx="20" cy="20" r="4"/>',
 'navigation':'<circle cx="20" cy="20" r="16"/><path d="m26 12-4 10-10 5 5-11z"/><path d="M20 0v4m0 32v4M0 20h4m32 0h4"/>',
 'decision':'<rect x="2" y="15" width="10" height="10" rx="2"/><rect x="28" y="1" width="10" height="10" rx="2"/><rect x="28" y="29" width="10" height="10" rx="2"/><path d="M12 20h8V6h8m-8 14v14h8"/>'
}

def publication_html(pub, lang):
    authors = esc(pub['authors']).replace('Letian Sun','<strong>Letian Sun</strong>')
    link = f'<a class="pub-link" href="{pub["url"]}" rel="noopener">DOI</a>' if pub['url'] else ''
    return f'''<article class="publication"><div class="pub-year">{pub['year']}</div><div><h3 class="pub-title">{esc(pub['title'])}</h3><p class="authors">{authors}</p><div class="pub-meta"><span>{esc(pub['venue'])}</span><span class="badge">{txt(pub['status'],lang)}</span>{link}</div><p class="pub-abstract">{txt(pub['text'],lang)}</p></div></article>'''

def heading(title, label='', hint=''):
    return f'<div class="section-heading"><div>{f"<p class=section-label>{label}</p>" if label else ""}<h2>{title}</h2></div>{f"<p>{hint}</p>" if hint else ""}</div>'

def home(lang):
    l=LABELS[lang]; homepath='/zh/' if lang=='zh' else '/'; name=txt(DATA['name'],lang)
    other='Letian Sun' if lang=='zh' else '孙乐天'
    interests=''.join(f'''<article class="research-item"><svg class="research-icon" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true">{ICONS[r['icon']]}</svg><h3>{txt(r['title'],lang)}</h3><p>{txt(r['text'],lang)}</p><div class="tags">{esc(r['tags'])}</div></article>''' for r in DATA['interests'])
    pubs=''.join(publication_html(p,lang) for p in DATA['publications'])
    internship=DATA['internship']
    tracks=''.join(f'<div class="track"><h3>{txt(t["title"],lang)}</h3>{list_html(tr(t["bullets"],lang))}</div>' for t in internship['tracks'])
    projects=''.join(f'''<article class="project" id="{p['id']}"><div class="project-kind">{txt(p['kind'],lang)}</div><h3>{txt(p['title'],lang)}</h3><p>{txt(p['summary'],lang)}</p><details><summary>{l['more']}</summary><div>{list_html(tr(p['bullets'],lang))}</div></details><div class="tags">{esc(p['tags'])}</div></article>''' for p in DATA['projects'])
    additional=''.join(f'<article><h3>{txt(p["title"],lang)}</h3><p>{txt(p["text"],lang)}</p></article>' for p in DATA['additional_projects'])
    education=''.join(f'<article class="education-row"><div><h3>{txt(e["institution"],lang)}</h3><p>{txt(e["degree"],lang)}</p><p class="detail">{txt(e["detail"],lang)}</p></div><div class="date">{txt(e["date"],lang)}</div></article>' for e in DATA['education'])
    awards=''.join(f'<article class="award"><h3>{txt(a["title"],lang)}</h3><p>{txt(a["detail"],lang)}</p></article>' for a in DATA['awards'])
    skills=''.join(f'<div><h3>{txt(s["title"],lang)}</h3><p>{txt(s["items"],lang)}</p></div>' for s in DATA['skills'])
    return page(lang,f'''<main id="main"><div class="wrap"><section class="hero" id="about"><div><p class="eyebrow">HKU · SAIL LAB</p><h1>{name}</h1><div class="native-name">{other}</div><p class="hero-intro">{txt(DATA['intro'],lang)}</p><div class="hero-actions"><a class="button primary" href="{homepath}cv/">{l['viewcv']}</a><a class="button" href="/files/Letian_Sun_CV_{lang.upper()}.pdf" download>{l['download']}</a><a class="button" href="mailto:{DATA['email']}">{l['email']}</a></div><div class="hero-note"><span>{'MPhil · Data and Systems Engineering' if lang=='en' else 'MPhil · 数据与系统工程'}</span><a href="{DATA['github']}">GitHub</a></div></div><div class="portrait-frame"><img class="portrait" src="/assets/portrait.jpg" alt="{l['portrait']}" width="900" height="900" fetchpriority="high"><p class="photo-caption">{l['photocaption']}</p></div></section>
    <div class="affiliation-band"><div><small>{l['current']}</small><strong>{txt(DATA['education'][0]['institution'],lang)}</strong></div><div><small>{l['lab']}</small><strong>Safe Autonomy and Interactive Learning Lab</strong></div><div><small>{l['focus']}</small><strong>{l['focusvalue']}</strong></div></div>
    <section class="section" id="research">{heading(l['interests'],hint=l['interesthint'])}<div class="research-grid">{interests}</div></section></div>
    <section class="section tinted" id="publications"><div class="wrap">{heading(l['publications'],l['selected'],l['pubhint'])}{pubs}</div></section>
    <section class="section" id="experience"><div class="wrap">{heading(l['internship'])}<div class="experience-grid"><div class="experience-side"><h3>{txt(internship['company'],lang)}</h3><p class="role">{txt(internship['role'],lang)}</p><p class="date">{txt(internship['date'],lang)}</p></div><div>{tracks}</div></div></div></section>
    <section class="section tinted" id="projects"><div class="wrap">{heading(l['projects'],hint=l['projecthint'])}<div class="projects-grid">{projects}</div><div class="additional-projects">{additional}</div></div></section>
    <section class="section" id="education"><div class="wrap">{heading(l['education'])}{education}</div></section>
    <section class="section tinted" id="awards"><div class="wrap">{heading(l['awards'],hint=l['awardhint'])}<div class="awards-grid">{awards}</div><div class="skills-grid">{skills}</div></div></section>
    <section class="contact" id="contact"><div class="wrap"><div><h2>{l['connect']}</h2><p>{l['connecttext']}</p></div><div class="contact-links"><a href="mailto:{DATA['email']}">{DATA['email']}</a><a href="{DATA['github']}">github.com/LETIANSUN</a></div></div></section></main>''')

def cv_page(lang):
    l=LABELS[lang]
    education=''.join(f'<article class="cv-entry"><h3>{txt(e["institution"],lang)}</h3><div class="date">{txt(e["date"],lang)}</div><p>{txt(e["degree"],lang)}<br>{txt(e["detail"],lang)}</p></article>' for e in DATA['education'])
    internship=DATA['internship']
    tracks=''.join(f'<p><strong>{txt(t["title"],lang)}</strong></p>{list_html(tr(t["bullets"],lang))}' for t in internship['tracks'])
    projects=''.join(f'<article class="cv-entry"><h3>{txt(p["title"],lang)}</h3><div class="date">{txt(p["kind"],lang)}</div>{list_html(tr(p["bullets"],lang))}</article>' for p in DATA['projects'])
    additional=''.join(f'<article class="cv-entry"><h3>{txt(p["title"],lang)}</h3><p>{txt(p["text"],lang)}</p></article>' for p in DATA['additional_projects'])
    awards=list_html([tr(a['title'],lang)+' · '+tr(a['detail'],lang) for a in DATA['awards']])
    skills=''.join(f'<p><strong>{txt(s["title"],lang)}</strong>: {txt(s["items"],lang)}</p>' for s in DATA['skills'])
    section=lambda title,body:f'<section class="cv-section"><h2>{title}</h2>{body}</section>'
    body=f'''<main id="main"><section class="cv-hero"><div class="wrap"><p class="eyebrow">{l['cvtitle']}</p><h1>{txt(DATA['name'],lang)}</h1><p>{txt(DATA['role'],lang)}<br><a class="text-link" href="mailto:{DATA['email']}">{DATA['email']}</a></p><div class="hero-actions"><a class="button primary" href="/files/Letian_Sun_CV_{lang.upper()}.pdf" download>{l['download']}</a><a class="button" href="/files/Letian_Sun_CV_{'ZH' if lang=='en' else 'EN'}.pdf" download>{l['downloadzh'] if lang=='en' else l['downloaden']}</a><button class="button print-button" data-print>{l['print']}</button></div></div></section><div class="wrap cv-main">'''
    body+=section(l['education'],education)
    body+=section(l['internship'],f'<article class="cv-entry"><h3>{txt(internship["company"],lang)}</h3><div class="date">{txt(internship["date"],lang)}</div><p>{txt(internship["role"],lang)}</p>{tracks}</article>')
    body+=section(l['publications'],''.join(publication_html(p,lang) for p in DATA['publications']))
    body+=section(l['research_exp'],projects+additional)
    body+=section(l['awards'],awards+f'<p>{txt(DATA["other_awards"],lang)}</p>')
    body+=section(l['skills'],skills)+'</div></main>'
    return page(lang,body,cv=True)

def main():
    for lang, prefix in [('en',''),('zh','zh')]:
        path=ROOT/prefix; path.mkdir(exist_ok=True)
        (path/'index.html').write_text(home(lang),encoding='utf-8')
        (path/'cv').mkdir(exist_ok=True)
        (path/'cv/index.html').write_text(cv_page(lang),encoding='utf-8')
    urls=['/','/zh/','/cv/','/zh/cv/']
    (ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{DATA["site"]}{p}</loc><lastmod>{DATA["updated"]}</lastmod></url>' for p in urls)+'</urlset>')
    (ROOT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+DATA['site']+'/sitemap.xml\n')
    # Preserve useful incoming links without retaining the template demo pages.
    redirects={'about/':'/','publications/':'/#publications','portfolio/':'/#projects','cv-json/':'/cv/','about.html':'/','assets/Curriculum_Vitae.pdf':'/files/Letian_Sun_CV_EN.pdf'}
    for old, target in redirects.items():
        if old.endswith('.pdf'): continue
        file=ROOT/old/'index.html' if old.endswith('/') else ROOT/old
        file.parent.mkdir(parents=True,exist_ok=True)
        file.write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta http-equiv="refresh" content="0;url={target}"><title>Letian Sun</title><link rel="canonical" href="{DATA["site"]}{target}"><a href="{target}">Continue to Letian Sun’s website</a></html>')
    (ROOT/'404.html').write_text(page('en','<main id="main" class="wrap section"><p class="eyebrow">404</p><h1>Page not found</h1><p>This page may have moved.</p><p><a class="text-link" href="/">Visit Letian Sun’s homepage</a></p></main>',title='Page not found | Letian Sun'))
    print('Generated four bilingual pages, redirects, sitemap and 404 page.')

if __name__=='__main__': main()
