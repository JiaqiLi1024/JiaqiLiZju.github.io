"""Generate both language editions with Python 3.9+ and no external packages."""
from pathlib import Path
from html import escape
from hashlib import sha256
import math

ROOT = Path(__file__).resolve().parents[1]
ATLAS_VERSION = sha256((ROOT / "lab/atlas.js").read_bytes()).hexdigest()[:12]
URL = "https://jiaqili1024.github.io/JiaqiLiZju.github.io/"
SCHOLAR = "https://scholar.google.com/citations?user=B_uojoIAAAAJ&hl=en"
ORCID = "https://orcid.org/0000-0002-4626-9000"
GITHUB = "https://github.com/JiaqiLi1024"
EMAILS = ("lijq2@shanghaitech.edu.cn", "jiaqili@zju.edu.cn")
PAGES = ("", "about/", "publications/")
# Year, venue, title, authors, DOI, optional code repository
papers = [
 (2026, "Bioinformatics", "DeepGeSeq: deep learning library for genomic sequence modeling and analysis", "Li J", "10.1093/bioinformatics/btag584", "JiaqiLi1024/DeepGeSeq"),
 (2026, "bioRxiv", "Sequence-based modeling of plant epigenomes reveals cell-type-specific cis-regulatory grammar", "Yao J, Li J, Zhang X, et al.", "10.64898/2026.07.22.740070", ""),
 (2026, "bioRxiv", "S2F-Agent: Harnessing sequence-to-function models for verifiable genome interpretation", "Li J, Qin T, Li J, Bao Z", "10.64898/2026.05.13.724757", "JiaqiLi1024/s2f-agent"),
 (2025, "Nature Communications", "OmniReg-GPT: a high-efficiency foundation model for comprehensive genomic sequence understanding", "Wang A, Li J, et al.", "10.1038/s41467-025-65066-7", "wawpaopao/OmniReg-GPT"),
 (2024, "Advanced Science", "Mapping cell atlases at the single-cell level", "Ye F, Wang J, Li J, Mei Y, Guo G", "10.1002/advs.202305449", ""),
 (2023, "Nature Communications", "An analytical framework for decoding cell type-specific genetic variation of gene regulation", "Xiao Y, Wang J, Li J, et al.", "10.1038/s41467-023-39538-7", ""),
 (2023, "Nucleic Acids Research", "Construction of a cross-species cell landscape at single-cell level", "Wang R, Zhang P, Wang J, et al.", "10.1093/nar/gkac633", ""),
 (2022, "Nature Genetics", "Deep learning of cross-species single-cell landscapes identifies conserved regulatory programs underlying cell types", "Li J, Wang J, Zhang P, et al.", "10.1038/s41588-022-01197-7", "JiaqiLi1024/Nvwa"),
 (2022, "Nature Genetics", "Deciphering single-cell transcriptional programs across species", "Li J, Guo G", "10.1038/s41588-022-01198-6", ""),
 (2021, "Cell Reports", "Tracing cell-type evolution by cross-species comparison of cell atlases", "Wang J, Sun H, Jiang M, Li J, et al.", "10.1016/j.celrep.2021.108803", ""),
 (2020, "Cell Regeneration", "Comparison of Scanpy-based algorithms to remove the batch effect from single-cell RNA-seq data", "Li J, Yu C, Ma L, et al.", "10.1186/s13619-020-00041-9", ""),
 (2026, "bioRxiv", "Hierarchical Encoding of Regulatory Mechanisms and Expression Syntax by a foundational genomic sequence-to-function model", "Li J", "10.64898/2026.01.10.698352", ""),
 (2022, "Nature Communications", "Construction of the axolotl cell landscape using combinatorial hybridization sequencing at single-cell resolution", "Ye F, Zhang G, E W, et al.", "10.1038/s41467-022-31879-z", ""),
 (2020, "Journal of Hematology &amp; Oncology", "A single-cell survey of cellular hierarchy in acute myeloid leukemia", "Wu J, Xiao Y, Sun J, et al.", "10.1186/s13045-020-00941-y", ""),
 (2020, "Kidney Diseases", "Localization of Cell Receptor-Related Genes of SARS-CoV-2 in the Kidney through Single-Cell Transcriptome Analysis", "Chen Q, Li J, Xiang Z, et al.", "10.1159/000508162", ""),
]
# Append new papers above. Keep home page selections stable across additions.
by_year = sorted(range(len(papers)), key=lambda i: -papers[i][0])

def svg(paths, size=20, box=24):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 {box} {box}" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">{paths}</svg>'

arrow = svg('<path d="M4 12h16m-7-7 7 7-7 7"/>')
out = svg('<path d="M5 19 19 5M6 5h13v13"/>',16)
globe = svg('<circle cx="12" cy="12" r="10"/><ellipse cx="12" cy="12" rx="4.4" ry="10"/><path d="M2 12h20"/>',17)
menu = svg('<path d="M2 6h20M2 12h20M2 18h20"/>',24)

def icon(kind):
    if kind == 'dna':
        path = ''.join(f'<path d="M{x} {24-h:.1f}v{h*2:.1f}"/>' for x in range(2,48,3)
                       for h in [2+16*abs(math.sin((x-2)*.164))**2])
    elif kind == 'evolution':
        path = '<path d="M24 45V32L10 20V9M24 32l14-12V9M10 20l9-6V4M38 20l-9-6V4M10 20l-7-4M38 20l7-4"/>'
        path += ''.join(f'<circle cx="{x}" cy="{y}" r="2.2" fill="currentColor"/>' for x,y in [(10,9),(38,9),(19,4),(29,4),(3,16),(45,16),(24,32)])
    else:
        path = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/><circle cx="{x-1}" cy="{y+1}" r="{r*.3}" fill="currentColor"/>' for x,y,r in [(13,14,9),(35,12,6),(32,34,10),(10,36,5)])
    return svg(path,46,48)

def tr(en, cn):
    return cn if zh else en

def link(url, text):
    return f'<a class="link" href="{escape(url)}">{text} {out}</a>'

def profiles():
    return '<div class="links">'+link(SCHOLAR, 'Google Scholar')+link(ORCID, 'ORCID')+link(GITHUB,'GitHub')+'</div>'

def href(path='', anchor=''):
    if path == page and anchor:
        return '#'+anchor
    return prefix+path+'index.html'+('#'+anchor if anchor else '')

def heading(title, action=''):
    return f'<div class="section-head"><h2>{title}</h2>{action}</div>'

def is_preprint(i):
    return papers[i][1] == 'bioRxiv'

def render_papers(selected):
    result=''
    for i in selected:
        year, venue, title, authors, doi, repo = papers[i]
        pre = is_preprint(i)
        kind = 'preprint' if pre else 'journal'
        if pre:
            venue += tr(' · Preprint',' · 预印本')
        code = link('https://github.com/'+repo,tr('Code','代码')) if repo else ''
        result += f'''<article class="paper" data-kind="{kind}">
        <time>{year}</time><div><span class="venue">{venue}</span>
        <h3 lang="en"><a href="https://doi.org/{doi}">{title} {out}</a></h3>
        <span class="authors">{authors}</span></div>{code}</article>'''
    return '<div class="papers">'+result+'</div>'

def home():
    intro=tr('Jiaqi Li’s lab uses AI and single-cell genomics to study how DNA shapes cell identity and how gene regulation evolves across species.',
             '李佳琦实验室结合人工智能与单细胞组学，研究 DNA 序列如何塑造细胞特性，以及基因调控机制如何在不同物种间演化。')
    topics=[
      ('dna', tr('DNA sequence','DNA 序列'), tr('DNA sequence to function','从 DNA 序列到功能'),
       tr('Can we predict which genes a cell will switch on from its DNA sequence?',
          '能否从 DNA 序列预测某类细胞会表达哪些基因？'),
       tr('We build models that read long stretches of DNA to predict gene expression and chromatin activity. We compare their predictions with experimental measurements in different cell types.',
          '我们开发能读取长片段 DNA 的模型，预测基因表达和染色质活性，并在不同细胞类型中将预测结果与实验数据对照。'),3),
      ('cell', tr('Single-cell atlas','单细胞图谱'), tr('Single-cell omics','单细胞组学'),
       tr('How do cells with the same DNA take on different identities and change state?',
          '拥有相同 DNA 的细胞如何分化为不同类型，又如何改变自身状态？'),
       tr('We combine single-cell measurements of gene expression and chromatin accessibility with spatial maps of tissues. These data help us identify what distinguishes cell types and how nearby cells respond to one another during inflammation.',
          '我们结合单细胞基因表达、染色质可及性和空间转录组数据，构建组织中的细胞图谱，寻找区分细胞类型的调控特征，并研究炎症过程中相邻细胞如何相互影响。'),4),
      ('evolution', tr('Regulatory evolution','调控演化'), tr('Regulatory evolution','基因调控的演化'),
       tr('Which parts of a cell’s regulatory program persist as species diverge?',
          '物种分化后，哪些细胞调控机制依然保守？'),
       tr('We compare single-cell atlases across species to trace the evolution of cell types. By linking these atlases to genome sequences, we look for regulatory changes that give rise to new traits.',
          '我们比较不同物种的单细胞图谱，追踪细胞类型的演化，并结合基因组序列，寻找与新性状出现相关的调控变化。'),7)]
    cards=''
    first_caption = escape(topics[0][1])
    for kind,caption,title,question,detail,pid in topics:
        cards+=f'''<article class="topic" data-illustration="{kind}" data-caption="{escape(caption)}"><div class="motif">{icon(kind)}</div><h3>{title}</h3>
        <p>{question}</p><details open><summary>{tr('Research details','研究详情')}<span aria-hidden="true">+</span></summary>
        <p>{detail}</p>{link("https://doi.org/"+papers[pid][4], tr("Related paper","相关论文"))}</details></article>'''
    projects=[
      (0,'DeepGeSeq',tr('A deep learning library for training and evaluating genomic sequence models.','用于训练与评估基因组序列模型的深度学习库。')),
      (2,'S2F-Agent',tr('An agent that links genome interpretations to the predictions behind them.','追溯基因组解读所依据的模型预测与证据。')),
      (3,'OmniReg-GPT',tr('A genomic language model for learning regulatory patterns in DNA.','从 DNA 序列中学习调控规律的基因组语言模型。')),
      (7,'Nvwa',tr('A model that connects DNA sequences to single-cell expression across species.','连接多物种 DNA 序列与单细胞基因表达的模型。'))]
    software=''.join(f'<article><h3>{link("https://github.com/"+papers[i][5],title)}</h3><p>{desc}</p></article>' for i,title,desc in projects)
    all_link=f'<a class="link" href="{href("publications/")}">{tr("View publications","论文列表")} {arrow}</a>'
    return f'''<section class="hero"><div class="wrap hero-grid">
    <div class="intro"><div class="eyebrow">{tr('ShanghaiTech University','上海科技大学')}</div>
    <h1>Mol-AI-Qlab</h1><p>{intro}</p>
    <div class="actions"><a class="button" href="#research">{tr('Explore research','探索研究')} <span class="down">{arrow}</span></a>
    <a class="link" href="{href("about/")}">{tr('Meet Jiaqi Li','关于李佳琦')} {arrow}</a></div></div>
    <figure><canvas id="atlas" role="img" width="1400" height="1000" aria-label="{first_caption}"></canvas>
    <figcaption><span id="counter">01 / 03</span><span id="caption" aria-live="polite">{first_caption}</span>
    <button data-step="-1" aria-label="{tr('Previous illustration','上一幅示意图')}">{arrow}</button>
    <button data-step="1" aria-label="{tr('Next illustration','下一幅示意图')}">{arrow}</button></figcaption></figure>
    </div></section>
    <section class="wrap block" id="research">{heading(tr('Research','研究方向'))}<div class="topics">{cards}</div></section>
    <section class="wrap block" id="publications">{heading(tr('Selected publications','代表性论文'),all_link)}
    {render_papers([0,3,5,7])}</section>
    <section class="wrap block" id="preprints">{heading(tr('Preprints','预印本'))}
    {render_papers(i for i in by_year if is_preprint(i))}</section>
    <section class="wrap block" id="software">{heading(tr('Software','开源软件'),link(GITHUB,'GitHub'))}
    <div class="software">{software}</div></section>'''

def about():
    positions = [
      (tr('2026–present','2026 至今'),tr('Principal Investigator','课题组长'),tr('ShanghaiTech University','上海科技大学')),
      ('2024–2026',tr('Postdoctoral Fellow','博士后'),tr('Liangzhu Laboratory, Zhejiang University','浙江大学良渚实验室')),
      ('2019–2024',tr('PhD · Single-cell omics','博士 · 单细胞组学方向'),tr('Zhejiang University','浙江大学')),
      ('2015–2019',tr('BS · Agriculture','农学学士'),tr('Zhejiang University','浙江大学'))]
    career=''.join(f'<div><span>{dates}</span><h3>{role}</h3><p>{where}</p></div>' for dates,role,where in positions)
    return f'''<div class="wrap bio"><aside>
    <img class="portrait" src="{root}lab/jiaqi-li.jpg" alt="{tr("Illustration of Jiaqi Li at his desk","李佳琦在办公桌前的插画肖像")}" width="895" height="896">
    <div class="eyebrow">{tr("Principal investigator","课题组长")}</div>
    <h1>{tr("Jiaqi Li","李佳琦")}</h1>
    <p>{tr("李佳琦 · PhD","Jiaqi Li, PhD")}</p>{profiles()}</aside>
    <article><h2>{tr('About me','个人简介')}</h2>
    <p>{tr('I lead Mol-AI-Qlab at ShanghaiTech University’s School of Life Science and Technology. I study how cells read the genome. A question that guides my work is how cells with the same DNA come to express different sets of genes.', '我在上海科技大学生命科学与技术学院主持 Mol-AI-Qlab 课题组。我一直想理解，拥有相同 DNA 的细胞，为什么会表达不同的基因？')}</p>
    <p>{tr('I began by comparing the genomes of two closely related moth species. During my PhD at Zhejiang University, I turned to single-cell atlases, using deep learning to identify regulatory programs shared across species.', '本科期间，我从两种近缘茶尺蠖的比较基因组研究入手。在浙江大学攻读博士学位期间，我转向单细胞图谱研究，利用深度学习寻找不同物种共有的基因调控程序。')}</p>
    <p>{tr('My group now develops models that predict regulatory activity from DNA. We use them to investigate how regulation evolves and how genetic variation contributes to disease.', '现在，我们开发从 DNA 序列预测调控活性的模型，用它们研究基因调控如何演化，以及遗传变异如何参与疾病的发生。')}</p>
    <a class="link" href="{href("publications/")}">{tr("View publications","查看论文")} {arrow}</a>
    <h2>{tr("Appointments and education","工作与教育经历")}</h2><div class="timeline">{career}</div>
    <h2>{tr("Teaching and service","教学与学术服务")}</h2>
    <p>{tr('I taught single-cell omics as a teaching assistant at Zhejiang University from 2022 to 2024. I have also reviewed manuscripts for <i>Nature Communications</i>.','2022 至 2024 年，我在浙江大学担任“单细胞组学”课程助教，也曾为 <i>Nature Communications</i> 审稿。')}</p>
    </article></div>'''

def publications():
    buttons=''.join(f'<button data-filter="{k}" aria-pressed="{str(k=="all").lower()}">{name}</button>' for k,name in
                    [('all',tr('All','全部')),('journal',tr('Journal articles','期刊论文')),('preprint',tr('Preprints','预印本'))])
    return f'''<section class="wrap listing"><div class="eyebrow">Mol-AI-Qlab</div>
    <h1>{tr("Publications","研究论文")}</h1>
    <div class="filters"><div>{buttons}</div><div class="links">{link(SCHOLAR,"Google Scholar")}{link(ORCID,"ORCID")}</div></div>
    {render_papers(by_year)}</section>'''

def shell():
    title=tr('Mol-AI-Qlab | ShanghaiTech University','Mol-AI-Qlab 李佳琦实验室 | 上海科技大学')
    desc=tr('Mol-AI-Qlab, led by Jiaqi Li at ShanghaiTech University, studies gene regulation with AI and single-cell genomics.', '上海科技大学李佳琦实验室 Mol-AI-Qlab，研究人工智能、单细胞组学与基因调控。')
    if page:
        title=({'about/':tr('Jiaqi Li','李佳琦'),'publications/':tr('Publications','论文')}[page]+' | '+title)
    nav=''
    for target, anchor, name in [
      ('','research',tr('Research','研究方向')), ('publications/','',tr('Publications','论文')),
      ('','preprints',tr('Preprints','预印本')), ('','software',tr('Software','软件')),
      ('about/','',tr('Jiaqi Li','李佳琦')), (page,'contact',tr('Contact','联系'))]:
        current=' aria-current="page"' if target==page and not anchor else ''
        nav+=f'<a href="{href(target,anchor)}"{current}>{name}</a>'
    brand=f'<a class="brand" href="{href()}"><img alt="" width="40" height="40" src="{root}lab/mark.svg">Mol-AI-Qlab</a>'
    body={'':home,'about/':about,'publications/':publications}[page]()
    contact = '<br>'.join(link('mailto:' + address, address) for address in EMAILS)
    return f'''<!doctype html>
<html lang="{tr('en','zh-CN')}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{URL+lang+page}">
<link rel="alternate" hreflang="en" href="{URL+page}">
<link rel="alternate" hreflang="zh-CN" href="{URL+'zh/'+page}">
<link rel="icon" href="{root}lab/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}lab/site.css">
<script defer src="{root}lab/site.js"></script>
{f'<script defer src="{root}lab/atlas.js?v={ATLAS_VERSION}"></script>' if not page else ''}
</head>
<body>
<a class="skip" href="#main">{tr('Skip to content','跳到正文')}</a>
<header><div class="wrap bar">{brand}<nav id="nav">{nav}</nav>
<a class="lang" href="{root+tr('zh/','')+page}index.html" lang="{tr('zh-CN','en')}">{globe}{tr('中文','EN')}</a>
<button class="menu" aria-controls="nav" aria-expanded="false" aria-label="{tr('Menu','菜单')}">{menu}</button>
</div></header>
<main id="main">{body}</main>
<footer id="contact"><div class="wrap">
<div><h2>{tr('Contact','联系我们')}</h2>{contact}
<p>{tr("School of Life Science and Technology","上海科技大学生命科学与技术学院")}<br>
{tr('ShanghaiTech University · Shanghai, China','中国 · 上海')}</p></div>
<div>{brand}{profiles()}</div></div></footer>
</body></html>
'''

def write(path,html):
    dest=ROOT/path
    dest.parent.mkdir(exist_ok=True,parents=True)
    dest.write_text(html,encoding='utf-8')

urls=[]
for zh in (False,True):
    lang='zh/' if zh else ''
    for page in PAGES:
        root='../'*(lang+page).count('/')
        prefix='../'*page.count('/')
        write(lang+page+'index.html',shell())
        urls.append(f'<url><loc>{URL+lang+page}</loc></url>')
write('sitemap.xml','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(urls)+'</urlset>')
for path in ('about.html','cv/index.html'):
    to='../'*path.count('/')+'about/index.html'
    write(path,f'<!doctype html><meta charset="utf-8"><title>Jiaqi Li</title><meta http-equiv="refresh" content="0;url={to}"><a href="{to}">Jiaqi Li</a>')
write('404.html',f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found | Mol-AI-Qlab</title><link rel="stylesheet" href="{URL}lab/site.css"><main class="wrap block"><h1>Page not found</h1><a class="link" href="{URL}">Mol-AI-Qlab →</a></main></html>')
