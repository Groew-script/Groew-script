# Gera os desenhos (SVG) do perfil. Muda os textos aqui e corre: python gen_assets.py
import os, textwrap
from xml.sax.saxutils import escape
os.chdir(os.path.dirname(os.path.abspath(__file__)))
FUNDO, BORDA, AZUL, CLARO, CREME, CINZA = "#0d1b3e", "#1d4ed8", "#3b82f6", "#22d3ee", "#e8e4da", "#94a3b8"

def guardar(nome, w, h, corpo):
    with open(nome, "w", encoding="utf-8") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Segoe UI, Arial, sans-serif">{corpo}</svg>')

def texto(x, y, t, tam=16, cor=CREME, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{tam}" fill="{cor}" {extra}>{escape(t)}</text>'

def caixa(w, h, x=0, y=0):
    return f'<rect x="{x+1}" y="{y+1}" width="{w-2}" height="{h-2}" rx="14" fill="{FUNDO}" stroke="{BORDA}" stroke-width="2"/>'

def paragrafo(x, y, t, largura, tam=16):
    return "".join(texto(x, y + i * (tam + 8), l, tam) for i, l in enumerate(textwrap.wrap(t, largura)))

meio = 'text-anchor="middle"'
guardar("header.svg", 880, 220, caixa(880, 220)
    + f'<path d="M2 170 Q220 130 440 170 T878 165 V206 Q878 218 866 218 H14 Q2 218 2 206Z" fill="{BORDA}" opacity=".45"/>'
    + texto(440, 92, "William Mateta", 48, CREME, meio + ' font-weight="bold"')
    + texto(440, 128, "Desenvolvedor Front-End · Luanda, Angola", 20, CLARO, meio)
    + texto(440, 195, "A caminho de Full Stack", 15, CREME, meio))

for nome, num, titulo in [("about","01","Sobre"),("services","02","O que eu faço"),("projects","03","Projectos em destaque"),
                          ("stack","04","Tecnologias"),("stats","05","Actividade"),("contact","06","Contacto")]:
    guardar(f"title-{nome}.svg", 880, 44, texto(2, 30, num + " /", 22, AZUL, 'font-weight="bold"')
        + texto(58, 30, titulo, 24, CLARO, 'font-weight="bold"') + f'<rect y="40" width="880" height="2" fill="{BORDA}"/>')

guardar("about.svg", 880, 130, caixa(880, 130) + paragrafo(30, 40,
    "Sou Técnico de Informática e estudante de Engenharia Informática na UCAN. Dedico-me ao Front-End, estou a aprofundar React e a estudar lógica de programação, PHP e Java. Procuro uma oportunidade para crescer na área tecnológica.", 98))

areas = [("Interfaces web","Páginas responsivas com HTML, CSS, JavaScript e React."),
         ("Projectos com PHP","Aplicações web com PHP e base de dados MySQL."),
         ("Suporte técnico","Instalação de sistemas, manutenção de hardware e apoio a utilizadores.")]
guardar("services.svg", 880, 140, "".join(caixa(280, 140, i*300) + texto(i*300+20, 38, t, 19, CLARO, 'font-weight="bold"')
    + paragrafo(i*300+20, 72, d, 30, 15) for i, (t, d) in enumerate(areas)))

projectos = [("veltron","Veltron","Assistente pessoal com IA para segurança, engenharia e estudo, em versão desktop e web.","Electron · Node.js · Gemini API"),
    ("djumbai","Djumbai","Plataforma cívica onde moradores registam problemas do bairro e acompanham a resolução.","PHP · MySQL · JavaScript"),
    ("pandora","Pandora","Gestão de biblioteca offline: livros, leitores e empréstimos.","PHP · MySQL · JavaScript"),
    ("house-edu","House Edu","Plataforma de streaming educacional com registo de alunos.","PHP · JavaScript · CSS")]
for slug, nome, desc, tec in projectos:
    guardar(f"project-{slug}.svg", 430, 190, caixa(430, 190) + texto(24, 42, nome, 24, CLARO, 'font-weight="bold"')
        + paragrafo(24, 74, desc, 46, 15) + texto(24, 162, tec, 13, CINZA) + texto(406, 162, "Ver →", 14, AZUL, 'text-anchor="end"'))

guardar("footer.svg", 880, 100, f'<path d="M0 40 Q220 0 440 40 T880 40 V100 H0Z" fill="{BORDA}"/>'
    + texto(440, 75, "Obrigado pela visita!", 20, CREME, meio))
