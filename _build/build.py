import json, urllib.parse
SITE="https://www.drandremeireles.com.br"
WA="https://wa.me/5511944989148?text="+urllib.parse.quote("Olá! Gostaria de agendar uma consulta com o Dr. André Meireles.")
TITLE="Hematologista em São Paulo – Dr. André Meireles | Onco-Hematologia"
DESC="Hematologista em São Paulo, com residência no Einstein Hospital Israelita e experiência internacional. Atendimento especializado em onco-hematologia."
REG="CRM-SP 229.148 · RQE 148160"
schema={"@context":"https://schema.org","@type":"Physician","name":"Dr. André Meireles","url":SITE+"/","image":SITE+"/assets/dr-andre-meireles.jpg","logo":SITE+"/assets/logo.png","telephone":"+55-11-94498-9148","email":"dr.andre.meireles@gmail.com","medicalSpecialty":["Hematologic"],"description":DESC,
 "address":{"@type":"PostalAddress","streetAddress":"Rua Gomes de Carvalho, 1356 - 5º andar","addressLocality":"São Paulo","addressRegion":"SP","postalCode":"04576-000","addressCountry":"BR"},
 "areaServed":"São Paulo","availableService":[{"@type":"MedicalProcedure","name":"Consulta presencial"},{"@type":"MedicalProcedure","name":"Teleconsulta"}]}
WA_SVG='<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3C9 3 3.3 8.6 3.3 15.6c0 2.2.6 4.4 1.7 6.3L3 29l7.3-1.9c1.8 1 3.8 1.5 5.8 1.5 7 0 12.7-5.6 12.7-12.6S23 3 16 3zm0 23.1c-1.8 0-3.6-.5-5.2-1.4l-.4-.2-4.3 1.1 1.2-4.2-.3-.4a10.4 10.4 0 0 1-1.6-5.5C5.4 9.8 10.2 5.1 16 5.1s10.6 4.7 10.6 10.5S21.8 26.1 16 26.1zm5.8-7.8c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.6 8.6 0 0 1-4.3-3.7c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4s-1.2 1.1-1.2 2.8 1.2 3.2 1.4 3.5c.2.2 2.4 3.7 5.8 5.1 2.2.9 3 1 4.1.8.7-.1 1.9-.8 2.2-1.5s.3-1.3.2-1.5c-.1-.1-.3-.2-.6-.3z"/></svg>'
def head(title,desc,path):
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Dr. André Meireles – Hematologia">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{SITE}/assets/dr-andre-meireles.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="/favicon.png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18030273665"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','AW-18030273665');</script>
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script>
</head>
<body>
<header><div class="wrap nav">
<a class="logo" href="/" aria-label="Dr. André Meireles – Hematologia, página inicial"><img src="/assets/logo.png" alt="André Meireles Hematologia" width="839" height="452"></a>
<nav aria-label="Menu principal"><ul><li><a href="/">Home</a></li><li><a href="/about">Sobre</a></li><li><a href="/#especialidades">Especialidades</a></li><li><a href="/#contato">Contato</a></li></ul></nav>
<a class="btn btn-sm" href="/#agendamento">Agende uma consulta</a>
</div></header>
'''
ABOUT_P='''<p>Médico especialista em <strong>Hematologia e Hemoterapia</strong>, com residência no <strong>Einstein Hospital Israelita</strong> e na Faculdade de Medicina da <strong>Universidade de São Paulo (FMUSP)</strong>, além de <strong>experiência internacional no City of Hope</strong>, na Califórnia, centro de referência mundial em oncologia e doenças hematológicas.</p>
<p>Possui experiência no manejo de <strong>doenças hematológicas benignas</strong>, como anemias, distúrbios de sangramento e trombose, bem como de <strong>doenças hematológicas malignas</strong>, incluindo doenças da medula óssea, linfomas, leucemias e mieloma múltiplo.</p>
<p>Além da prática clínica, mantém atuação acadêmica e científica, com participação em pesquisas e constante atualização nos principais congressos e diretrizes internacionais da especialidade.</p>
<p class="reg-line">Dr. André Meireles · Hematologia e Hemoterapia · '''+REG+'''</p>'''
ABOUT_IMG='<img src="/assets/dr-andre-meireles.jpg" alt="Dr. André Meireles, hematologista em São Paulo" width="1000" height="1014" loading="lazy">'
SPECS=[("Anemias","Investigação e tratamento das diferentes causas de anemia."),
("Ferritina e ferro","Ferritina alta, sobrecarga de ferro e deficiência de ferro."),
("Trombose","Tratamento da trombose, investigação de trombofilia e prevenção."),
("Sangramentos e plaquetas","Plaquetas baixas, hemofilia e outros distúrbios da coagulação."),
("Doenças da medula óssea","Síndromes mielodisplásicas, neoplasias mieloproliferativas e aplasia de medula."),
("Leucemias, linfomas e mieloma","Diagnóstico, tratamento e acompanhamento das doenças onco-hematológicas.")]
FOOT=f'''<footer><div class="wrap">
<div class="foot">
<div><img src="/assets/logo.png" alt="André Meireles Hematologia" width="839" height="452" loading="lazy"></div>
<div><h4>Menu</h4><ul><li><a href="/">Home</a></li><li><a href="/about">Sobre</a></li><li><a href="/#especialidades">Especialidades</a></li><li><a href="/#agendamento">Agendamento</a></li></ul></div>
<div><h4>Contato</h4><ul><li><a href="{WA}" target="_blank" rel="noopener">WhatsApp: (11) 94498-9148</a></li><li><a href="mailto:dr.andre.meireles@gmail.com">dr.andre.meireles@gmail.com</a></li><li>Rua Gomes de Carvalho, 1356 – 5º andar<br>Vila Olímpia – São Paulo, SP</li></ul></div>
</div>
<p class="legal">Responsável Técnico: André Meireles | {REG}<br>Copyright © 2026 – Todos os direitos reservados Dr. André Meireles<br>Hematologista na Vila Olímpia – São Paulo</p>
</div></footer>
<a class="wa" href="{WA}" target="_blank" rel="noopener" aria-label="Fale pelo WhatsApp">{WA_SVG}</a>
<script>
function conv(sel,label){{document.querySelectorAll(sel).forEach(function(a){{a.addEventListener('click',function(){{gtag('event','conversion',{{send_to:'AW-18030273665/'+label}});}});}});}}
conv('a[href^="https://wa.me"]','7hwQCKzZ-4wcEIHJwJVD');
/* Origem da visita no texto pronto do WhatsApp: o painel do consultório reconhece estas frases (repo secretaria-whatsapp, src/contatos.ts). */
(function(){{
var frases={{ads:'Olá! Vi o anúncio do Dr. André Meireles no Google e gostaria de agendar uma consulta.',google:'Olá! Encontrei o site do Dr. André Meireles no Google e gostaria de agendar uma consulta.',instagram:'Olá! Vim pelo Instagram do Dr. André Meireles e gostaria de agendar uma consulta.'}};
var q=new URLSearchParams(location.search),fonte=(q.get('utm_source')||'').toLowerCase(),de='',o='';
try{{de=new URL(document.referrer).hostname;}}catch(e){{}}
if(q.get('gclid')||q.get('gbraid')||q.get('wbraid')||(fonte==='google'&&/^(cpc|ppc|paid)/i.test(q.get('utm_medium')||'')))o='ads';
else if(/^(ig|instagram)/.test(fonte)||/(^|\\.)instagram\\.com$/.test(de))o='instagram';
else if(/(^|\\.)google\\.[a-z.]+$/.test(de))o='google';
try{{if(o)sessionStorage.setItem('origem',o);else o=sessionStorage.getItem('origem')||'';}}catch(e){{}}
if(frases[o])document.querySelectorAll('a[href^="https://wa.me"]').forEach(function(a){{a.href=a.href.split('?')[0]+'?text='+encodeURIComponent(frases[o]);}});
}})();
conv('a[href$="#agendamento"]','BGLuCN6siY0cEIHJwJVD');
</script>
</body></html>
'''
LIVANCE='''<style>#iframe-livance{width:1px;min-width:100%;}</style>
<iframe id="iframe-livance" title="Agendamento online" src="https://andrecostameireles-cag.healthoffices.com.br/Widget" frameborder="0" scrolling="no" style="overflow:hidden;"></iframe>
<script>if("undefined"==typeof jQuery){var a=document.createElement("script");a.type="text/javascript";a.src="https://code.jquery.com/jquery-3.2.1.slim.min.js";document.head.insertBefore(a,document.head.getElementsByTagName("script")[0])};</script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/iframe-resizer/3.6.0/iframeResizer.min.js"></script>
<script>iFrameResize({log:false},'#iframe-livance')</script>'''
MAP='<iframe class="map" title="Mapa: Rua Gomes de Carvalho, 1356, Vila Olímpia" src="https://www.google.com/maps?q=Rua+Gomes+de+Carvalho,+1356,+Vila+Ol%C3%ADmpia,+S%C3%A3o+Paulo+-+SP&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>'
cards="".join(f'<div class="card"><div class="bar"></div><h3>{t}</h3><p>{d}</p></div>' for t,d in SPECS)
index=head(TITLE,DESC,"/")+f'''<main>
<section class="hero"><div class="wrap">
<p class="kicker"><b>Dr. André Meireles</b> | Hematologia e Onco-Hematologia</p>
<h1>Experiência e cuidado especializado para uma saúde completa</h1>
<p class="reg">Hematologista na Vila Olímpia, São Paulo · Consultas presenciais e teleconsulta · {REG}</p>
<a class="btn" href="#agendamento">Agende uma consulta presencial ou online</a>
</div></section>
<section id="sobre"><div class="wrap about">
<div><h2>Sobre</h2>{ABOUT_P}</div>
<div>{ABOUT_IMG}</div>
</div></section>
<section id="especialidades" class="spec"><div class="wrap">
<h2>Especialidades</h2>
<div class="cards">{cards}</div>
</div></section>
<section id="contato"><div class="wrap">
<h2>Contato</h2>
<div class="contact-grid">
<div class="box"><h3>Fale com o consultório</h3>
<p><strong>WhatsApp:</strong> <a href="{WA}" target="_blank" rel="noopener">(11) 94498-9148</a></p>
<p><strong>Endereço:</strong> Rua Gomes de Carvalho, 1356 – 5º andar, Vila Olímpia – São Paulo, SP</p>
<p><strong>E-mail:</strong> <a href="mailto:dr.andre.meireles@gmail.com">dr.andre.meireles@gmail.com</a></p>
<p style="margin-top:20px"><a class="btn" href="{WA}" target="_blank" rel="noopener">Chamar no WhatsApp</a></p>
</div>
<div>{MAP}</div>
</div>
<div class="booking" id="agendamento">{LIVANCE}</div>
</div></section>
</main>
'''+FOOT
about=head("Sobre | Dr. André Meireles – Hematologista em São Paulo","Dr. André Meireles, hematologista e onco-hematologista em São Paulo. Residência no Einstein e na FMUSP, experiência internacional no City of Hope. "+REG+".","/about")+f'''<main>
<section><div class="wrap about">
<div><h2>Sobre</h2>{ABOUT_P}<p style="margin-top:28px"><a class="btn" href="/#agendamento">Agende uma consulta</a></p></div>
<div>{ABOUT_IMG}</div>
</div></section>
</main>
'''+FOOT
def rel(h,P):
    h=h.replace('="/assets/','="'+P+'assets/').replace('href="/favicon.png"','href="'+P+'favicon.png"')
    h=h.replace('href="/#','href="'+(P or '')+'#' if P else 'href="#').replace('href="/about"','href="'+P+'about/"').replace('href="/"','href="'+(P or './')+'"')
    return h
import os,sys
OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/site'
os.makedirs(OUT+'/about',exist_ok=True)
open(OUT+'/index.html','w').write(rel(index,''))
open(OUT+'/about/index.html','w').write(rel(about,'../'))
open(OUT+'/robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: '+SITE+'/sitemap.xml\n')
open(OUT+'/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n<url><loc>{SITE}/</loc></url>\n<url><loc>{SITE}/about</loc></url>\n</urlset>\n')
print('built')
