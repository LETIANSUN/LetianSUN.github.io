"""Build public, bilingual CV PDFs from the same data as the website."""
import json
import os
import shutil
from html import escape
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT=Path(__file__).resolve().parents[1]
D=json.loads((ROOT/'content/cv.json').read_text())
INK=colors.HexColor('#142638'); ACCENT=colors.HexColor('#176b63'); MUTED=colors.HexColor('#536271')

def tr(v,lang):return v[lang] if isinstance(v,dict) else v

def register_cjk():
    regular=os.environ.get('CV_FONT_REGULAR','/System/Library/Fonts/STHeiti Light.ttc')
    bold=os.environ.get('CV_FONT_BOLD','/System/Library/Fonts/STHeiti Medium.ttc')
    for name,path in [('CJK',regular),('CJK-Bold',bold)]:
        if not Path(path).is_file():raise FileNotFoundError('Set CV_FONT_REGULAR and CV_FONT_BOLD to Chinese-capable TrueType fonts.')
        pdfmetrics.registerFont(TTFont(name,path,subfontIndex=0))
    pdfmetrics.registerFontFamily('CJK',normal='CJK',bold='CJK-Bold',italic='CJK',boldItalic='CJK-Bold')

def build(lang):
    zh=lang=='zh'; font='CJK' if zh else 'Helvetica'; bold='CJK-Bold' if zh else 'Helvetica-Bold'
    styles={
      'name':ParagraphStyle('name',fontName=bold,fontSize=28,leading=34,textColor=INK,spaceAfter=6),
      'role':ParagraphStyle('role',fontName=font,fontSize=9.5,leading=15,textColor=MUTED),
      'section':ParagraphStyle('section',fontName=bold,fontSize=11,leading=16,textColor=ACCENT,spaceBefore=15,spaceAfter=8,keepWithNext=True),
      'title':ParagraphStyle('title',fontName=bold,fontSize=9.7,leading=14,textColor=INK,spaceAfter=3,keepWithNext=True,wordWrap='CJK' if zh else None),
      'meta':ParagraphStyle('meta',fontName=font,fontSize=8.4,leading=12.5,textColor=MUTED,spaceAfter=4,wordWrap='CJK' if zh else None),
      'body':ParagraphStyle('body',fontName=font,fontSize=9,leading=13.7,textColor=INK,spaceAfter=5,wordWrap='CJK' if zh else None),
      'bullet':ParagraphStyle('bullet',fontName=font,fontSize=8.7,leading=13.2,textColor=INK,leftIndent=10,firstLineIndent=-8,spaceAfter=4,wordWrap='CJK' if zh else None)
    }
    story=[]
    def p(text,kind='body'):return Paragraph(escape(str(text)),styles[kind])
    def add(text,kind='body'):story.append(p(text,kind))
    def section(en,cn):add(cn if zh else en,'section')
    def bullets(values):
        for text in values:add('• '+text,'bullet')
    add(tr(D['name'],lang),'name')
    add(tr(D['role'],lang),'role')
    add(D['email']+'  |  '+D['site'],'role')
    section('EDUCATION','教育背景')
    for e in D['education']:
        add(tr(e['institution'],lang),'title')
        add(tr(e['degree'],lang)+'  |  '+tr(e['date'],lang),'meta')
        add(tr(e['detail'],lang),'body')
    section('INTERNSHIP EXPERIENCE','实习经历')
    exp=D['internship']
    add(tr(exp['company'],lang),'title')
    add(tr(exp['role'],lang)+'  |  '+tr(exp['date'],lang),'meta')
    for t in exp['tracks']:
        add(tr(t['title'],lang),'title');bullets(tr(t['bullets'],lang))
    section('PUBLICATIONS','发表论文')
    for pub in D['publications']:
        add(pub['title'],'title')
        add(pub['authors'],'meta')
        add(pub['venue']+'  |  '+tr(pub['status'],lang),'meta')
        add(tr(pub['text'],lang),'body')
        if pub['url']:add(pub['url'],'meta')
        story.append(Spacer(1,4))
    story.append(PageBreak())
    section('RESEARCH & PROJECTS','科研与项目')
    for project in D['projects']:
        add(tr(project['title'],lang),'title')
        add(tr(project['kind'],lang),'meta')
        bullets(tr(project['bullets'],lang));story.append(Spacer(1,4))
    for project in D['additional_projects']:
        add(tr(project['title'],lang),'title');add(tr(project['text'],lang),'body')
    section('HONORS & AWARDS','获奖荣誉')
    for award in D['awards']:add(tr(award['title'],lang)+'  |  '+tr(award['detail'],lang),'body')
    add(tr(D['other_awards'],lang),'meta')
    section('SKILLS','技能')
    for skill in D['skills']:
        add(tr(skill['title'],lang)+': '+tr(skill['items'],lang),'body')
    def footer(canvas,doc):
        canvas.saveState();canvas.setStrokeColor(colors.HexColor('#dce4e7'));canvas.line(40,35,A4[0]-40,35)
        canvas.setFont(font,7.5);canvas.setFillColor(MUTED)
        canvas.drawString(40,22,'Letian Sun | '+D['site'])
        canvas.drawRightString(A4[0]-40,22,D['updated']+'  ·  '+str(doc.page));canvas.restoreState()
    path=ROOT/'files'/f'Letian_Sun_CV_{lang.upper()}.pdf'
    doc=SimpleDocTemplate(str(path),pagesize=A4,rightMargin=40,leftMargin=40,topMargin=36,bottomMargin=48,title=('孙乐天 个人简历' if zh else 'Letian Sun | Curriculum Vitae'),author='Letian Sun',subject='Public academic curriculum vitae',pageCompression=1)
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
    print(path.relative_to(ROOT))

if __name__=='__main__':
    register_cjk()
    (ROOT/'files').mkdir(exist_ok=True)
    for lang in ['en','zh']:build(lang)
    # Keep the previously published download URL useful, with the public CV.
    shutil.copy2(ROOT/'files/Letian_Sun_CV_EN.pdf',ROOT/'assets/Curriculum_Vitae.pdf')
