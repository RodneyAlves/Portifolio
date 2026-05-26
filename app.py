# -*- coding: utf-8 -*-
import streamlit as st
import streamlit.components.v1 as components
import os

st.set_page_config(
    page_title="Rodney Alves | Portfólio",
    page_icon="\U0001f4ca",
    layout="wide",
    initial_sidebar_state="collapsed",
)

CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Poppins:wght@300;400;500;600&display=swap');

    /* Base */
    .stApp { background-color: #0b0f1a; color: #e0e0e0; font-family: 'Poppins', sans-serif; }
    #MainMenu, footer, header { visibility: hidden; }
    .block-container { padding-top: 2rem; }

    /* Header */
    .nome-titulo {
        font-family: 'Playfair Display', serif;
        font-size: 3.4rem; font-weight: 700; color: #ffffff;
        margin-bottom: 0.2rem; letter-spacing: 1px;
    }
    .subtitulo {
        font-size: 0.9rem; font-weight: 400; color: #546e7a;
        letter-spacing: 4px; text-transform: uppercase; margin: 0.3rem 0 0.6rem 0;
    }
    .accent-line {
        width: 56px; height: 3px;
        background: linear-gradient(90deg, #1565c0, #42a5f5);
        border-radius: 2px; margin-bottom: 1.8rem;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] { gap: 2px; background: transparent; border-bottom: 1px solid #1e2d45; }
    .stTabs [data-baseweb="tab"] {
        background: transparent; color: #546e7a;
        font-family: 'Poppins', sans-serif; font-weight: 500; font-size: 0.95rem;
        padding: 10px 24px; border-radius: 8px 8px 0 0; border: none; transition: color 0.2s ease;
    }
    .stTabs [data-baseweb="tab"]:hover { color: #90caf9; background: #111827; }
    .stTabs [aria-selected="true"] { color: #ffffff !important; background: #111827 !important; }
    .stTabs [data-baseweb="tab-highlight"] { background-color: #1565c0 !important; height: 2px !important; }
    .stTabs [data-baseweb="tab-panel"] { padding-top: 1.8rem; }

    /* Section title */
    .section-title {
        font-size: 0.72rem; font-weight: 600; color: #546e7a;
        border-left: 3px solid #1565c0; padding-left: 10px;
        margin: 2rem 0 1rem 0; text-transform: uppercase; letter-spacing: 2px;
    }

    /* About */
    .about-box {
        background: #111827; border-radius: 12px; padding: 1.8rem 2rem;
        border: 1px solid #1e2d45; line-height: 1.9; color: #90a4ae; font-size: 0.96rem;
    }
    .about-box strong { color: #e0e0e0; }

    /* Skills */
    .skill-category { margin-bottom: 1.4rem; }
    .skill-cat-label {
        font-size: 0.63rem; font-weight: 600; color: #263238;
        text-transform: uppercase; letter-spacing: 2px; margin-bottom: 7px;
    }
    .skill-pill {
        display: inline-flex; align-items: center; gap: 5px;
        background: #111827; border: 1px solid #1e2d45; border-radius: 20px;
        padding: 5px 12px; margin: 3px; font-size: 0.82rem; color: #cfd8dc; font-weight: 500;
        transition: border-color 0.15s, color 0.15s, background 0.15s;
    }
    .skill-pill:hover { border-color: #1565c0; color: #ffffff; background: #0d1a2e; }
    .skill-pill.avancado      { border-color: #2e7d32; color: #a5d6a7; }
    .skill-pill.avancado:hover { border-color: #43a047; }
    .skill-pill.intermediario { border-color: #1565c0; color: #90caf9; }

    /* Contact */
    .contact-card {
        background: #111827; border: 1px solid #1e2d45; border-radius: 12px;
        padding: 0.9rem 1.3rem; display: flex; align-items: center; gap: 13px;
        margin-bottom: 0.6rem; transition: transform 0.15s, border-color 0.15s;
    }
    .contact-card:hover { transform: translateX(5px); border-color: #1565c0; }
    .contact-icon { font-size: 1.3rem; flex-shrink: 0; }
    .contact-label { font-size: 0.63rem; color: #37474f; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 2px; }
    .contact-card a { color: #90caf9; text-decoration: none; font-size: 0.88rem; font-weight: 500; }
    .contact-card a:hover { color: #ffffff; }

    /* Project cards */
    .project-card {
        background: #111827; border: 1px solid #1e2d45; border-radius: 14px;
        padding: 1.4rem; height: 100%; position: relative; overflow: hidden;
        transition: transform 0.2s, box-shadow 0.2s, border-color 0.2s;
    }
    .project-card::after {
        content: ''; position: absolute; top: 0; left: 0; right: 0; height: 3px;
        background: linear-gradient(90deg, #1565c0, #42a5f5); opacity: 0; transition: opacity 0.2s;
    }
    .project-card:hover { transform: translateY(-4px); box-shadow: 0 14px 36px rgba(21,101,192,0.2); border-color: #1565c0; }
    .project-card:hover::after { opacity: 1; }
    .project-card h3 { color: #eceff1; font-size: 1rem; margin: 0.4rem 0 0.5rem; font-weight: 600; }
    .project-card p  { color: #607d8b; font-size: 0.86rem; line-height: 1.65; }
    .project-badge {
        display: inline-block; font-size: 0.61rem; font-weight: 700;
        padding: 2px 8px; border-radius: 4px; text-transform: uppercase; letter-spacing: 1px;
    }
    .badge-pbi { background: #1e0d3a; color: #b39ddb; }
    .badge-py  { background: #0a1f12; color: #80cbc4; }

    /* Tags */
    .tag     { display: inline-block; background: #0d1a2e; color: #64b5f6; border: 1px solid #1e3a5f; border-radius: 10px; padding: 2px 9px; font-size: 0.74rem; margin: 3px 2px 0 0; }
    .tag-pbi { background: #150d2e; color: #ce93d8; border-color: #6a1b9a; }
    .tag-py  { background: #0a1f12; color: #a5d6a7; border-color: #2e7d32; }
    .tag-sql { background: #1a1700; color: #fff176; border-color: #f9a825; }

    /* Divider */
    .divider { border: none; border-top: 1px solid #1e2d45; margin: 2rem 0; }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# ── CABEÇALHO ────────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="nome-titulo">Rodney Alves</div>
<div class="subtitulo">Analista de Dados</div>
<div class="accent-line"></div>
""", unsafe_allow_html=True)

# ── ABAS ──────────────────────────────────────────────────────────────────────────────────────
tab_sobre, tab_projetos = st.tabs(["\U0001f464  Sobre mim", "\U0001f5c2  Projetos"])

# ══════════════════════════════════════════════════════════════════════════════
# SOBRE MIM
# ══════════════════════════════════════════════════════════════════════════════
with tab_sobre:
    col_bio, col_contact = st.columns([3, 2])

    with col_bio:
        st.markdown('<div class="section-title">Sobre mim</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="about-box">
            Analista de Dados especializado em <strong>intelig&ecirc;ncia comercial e an&aacute;lise estrat&eacute;gica</strong>,
            com forma&ccedil;&atilde;o em Finan&ccedil;as e p&oacute;s-gradua&ccedil;&atilde;o na &aacute;rea.<br><br>
            Atuo em uma das maiores consultorias imobili&aacute;rias do Brasil, desenvolvendo solu&ccedil;&otilde;es anal&iacute;ticas
            para empresas de grande porte como <strong>Ita&uacute;, Americanas, Casas Bahia e Grupo RD</strong> &mdash; o que exige
            precis&atilde;o t&eacute;cnica, compreens&atilde;o de neg&oacute;cios e capacidade de lidar com dados em escala.<br><br>
            Tenho conhecimento em <strong>Python, SQL, Power BI e Excel</strong>, e venho expandindo o escopo de atua&ccedil;&atilde;o
            com a integra&ccedil;&atilde;o de ferramentas de <strong>intelig&ecirc;ncia artificial</strong> na gest&atilde;o e
            automa&ccedil;&atilde;o de pipelines de dados.<br><br>
            Perfil orientado &agrave; inova&ccedil;&atilde;o, com capacidade de transformar dados complexos em
            informa&ccedil;&otilde;es acion&aacute;veis para decis&otilde;es estrat&eacute;gicas.
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="section-title">Habilidades</div>', unsafe_allow_html=True)

        habilidades = [
            ("\U0001f4ca", "Power BI",             "intermediario", "Intermediario"),
            ("\U0001f4cb", "Excel",                "avancado",      "Avan&ccedil;ado"),
            ("\U0001f40d", "Python",               "",              None),
            ("\U0001f5c4", "SQL",                  "",              None),
            ("\U0001f310", "Streamlit",            "",              None),
            ("\U0001f916", "Claude AI",            "",              None),
            ("\U0001f419", "Git / GitHub",         "",              None),
            ("\U0001f4de", "CRM Ploomes",          "",              None),
            ("\U0001f517", "API",                  "",              None),
            ("\U0001f504", "Automa&ccedil;&atilde;o", "",           None),
            ("\U0001f4c8", "An&aacute;lise de Dados", "",           None),
            ("\U0001f4ca", "Data Driven",          "",              None),
            ("\U0001f3e0", "Real Estate",          "",              None),
            ("\U0001f5c2", "Arquitetura de Dados", "",              None),
            ("☁",          "BigQuery",             "",              None),
            ("\U0001f504", "ETL",                  "",              None),
            ("\U0001f4b5", "Finan&ccedil;as",      "",              None),
        ]

        pills = []
        for icon, nome, cls, nivel in habilidades:
            nivel_html = f' <small style="opacity:.55">&middot; {nivel}</small>' if nivel else ""
            pills.append(f'<span class="skill-pill {cls}">{icon} {nome}{nivel_html}</span>')
        st.markdown(f"<div style='margin-top:0.5rem'>{''.join(pills)}</div>", unsafe_allow_html=True)

    with col_contact:
        st.markdown('<div class="section-title">Contato</div>', unsafe_allow_html=True)
        contatos = [
            ("\U0001f4e7", "E-mail",   "rodneyalves98@gmail.com",       "mailto:rodneyalves98@gmail.com"),
            ("\U0001f4bc", "LinkedIn", "linkedin.com/in/rodney-alves-", "https://www.linkedin.com/in/rodney-alves-/"),
            ("\U0001f419", "GitHub",   "github.com/RodneyAlves",        "https://github.com/RodneyAlves"),
            ("\U0001f4f1", "WhatsApp", "(31) 99384-2743",               "https://wa.me/5531993842743"),
        ]
        for icon, label, texto, link in contatos:
            st.markdown(f"""
            <div class="contact-card">
                <span class="contact-icon">{icon}</span>
                <div>
                    <div class="contact-label">{label}</div>
                    <a href="{link}" target="_blank">{texto}</a>
                </div>
            </div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# PROJETOS
# ══════════════════════════════════════════════════════════════════════════════
with tab_projetos:

    PBI_LOGISTICA = "https://app.powerbi.com/view?r=eyJrIjoiZDUwNmUyODktNzkyOS00MjdkLWFhYTctYjdkMWM3MjU1YmNkIiwidCI6ImFlNjgzOTRhLTNjMzctNDk1NS05ZmUzLWI0MWVmYWQ5ZmYwMSJ9"
    PBI_VENDAS    = "https://app.powerbi.com/view?r=eyJrIjoiYTUyM2MxNDItYmI3OS00MGE1LTllNjUtMjY5NTk1NTY3NmVkIiwidCI6ImFlNjgzOTRhLTNjMzctNDk1NS05ZmUzLWI0MWVmYWQ5ZmYwMSJ9"
    PBI_ELETRO    = "https://app.powerbi.com/view?r=eyJrIjoiYmRkZWYyN2MtNWJjOS00MTQxLTliZDYtYmE5ZTk5MmFlYzUwIiwidCI6ImFlNjgzOTRhLTNjMzctNDk1NS05ZmUzLWI0MWVmYWQ5ZmYwMSJ9"

    projetos = [
        {
            "titulo": "\U0001f69a Dashboard de Log&iacute;stica",
            "descricao": "KPIs essenciais do setor de frete: OTIF, Pedidos no Prazo, Custos, Taxa de Devolu&ccedil;&otilde;es, Order Cycle Time, Pedidos por Cliente e por Modal e Mapa Geogr&aacute;fico.",
            "tags": [("Power BI","pbi"),("DAX","pbi"),("KPIs","pbi")],
            "pbi_link": PBI_LOGISTICA,
            "pbi_key": "pbi_logistica",
        },
        {
            "titulo": "\U0001f4b0 Dashboard de Vendas",
            "descricao": "An&aacute;lise completa de vendas em grande escala: Receita, Margem, Pedidos, Ranking de Vendedores, Pareto, An&aacute;lise Temporal, RFV, Hist&oacute;rico de Clientes e &Aacute;rvore de Decomposi&ccedil;&atilde;o.",
            "tags": [("Power BI","pbi"),("DAX","pbi"),("RFV","pbi")],
            "pbi_link": PBI_VENDAS,
            "pbi_key": "pbi_vendas",
        },
        {
            "titulo": "\U0001f4f1 Dashboard de Eletr&ocirc;nicos",
            "descricao": "Desempenho de lojas f&iacute;sicas e virtuais: Receita Bruta, Desconto, Margem, Desempenho por Marca, Compara&ccedil;&atilde;o YoY, Mapa de Vendas, Categoria, Share e Decomposi&ccedil;&atilde;o.",
            "tags": [("Power BI","pbi"),("DAX","pbi"),("YoY","pbi")],
            "pbi_link": PBI_ELETRO,
            "pbi_key": "pbi_eletro",
        },
        {
            "titulo": "\U0001f3e5 Custos de Aluguel: FARMA X vs Concorrentes",
            "descricao": "Estudo comparativo de 2.971 contratos de aluguel em 31 estados. An&aacute;lise de KPIs, Pareto, heatmap geogr&aacute;fico e recomenda&ccedil;&otilde;es estrat&eacute;gicas de renegocia&ccedil;&atilde;o.",
            "tags": [("Python","py"),("Pandas","py"),("Matplotlib","py"),("NumPy","py")],
            "notebook": "analise_farmax.html",
            "nb_key": "nb_farmax",
        },
        {
            "titulo": "⚽ Brasileir&atilde;o &mdash; An&aacute;lise &amp; Ci&ecirc;ncia de Dados",
            "descricao": "EDA completa do Campeonato Brasileiro (2003&ndash;2025): 9.165 partidas, ranking de clubes por aproveitamento, artilheiros hist&oacute;ricos, an&aacute;lise de cart&otilde;es, estat&iacute;sticas t&aacute;ticas e desempenho por estado.",
            "tags": [("Python","py"),("Pandas","py"),("Matplotlib","py"),("Seaborn","py")],
            "notebook": "analise_brasileirao.html",
            "nb_key": "nb_brasileirao",
        },
        {
            "titulo": "\U0001f4c8 Previs&atilde;o de Vendas com Regress&atilde;o Linear",
            "descricao": "Modelo de regress&atilde;o linear para prever quantidade de vendas com base em investimento em marketing. Com R$ 100.000 investidos, o modelo prev&ecirc; ~973 unidades.",
            "tags": [("Python","py"),("Scikit-learn","py"),("Matplotlib","py"),("Pandas","py")],
            "notebook": "previsao_vendas.html",
            "nb_key": "nb_previsao",
        },
    ]

    cor_map = {"pbi": "tag-pbi", "py": "tag-py", "sql": "tag-sql"}

    if "projeto_aberto" not in st.session_state:
        st.session_state["projeto_aberto"] = None

    for i in range(0, len(projetos), 3):
        cols = st.columns(3)
        for j, col in enumerate(cols):
            if i + j < len(projetos):
                p = projetos[i + j]
                tags_html = " ".join(
                    f'<span class="tag {cor_map.get(t[1], "")}">{t[0]}</span>'
                    for t in p["tags"]
                )
                chave = p.get("pbi_key") or p.get("nb_key")
                aberto = st.session_state["projeto_aberto"] == chave
                badge = '<span class="project-badge badge-pbi">Power BI</span>' if p.get("pbi_link") else '<span class="project-badge badge-py">Python</span>'
                with col:
                    st.markdown(f"""
                    <div class="project-card">
                        {badge}
                        <h3>{p["titulo"]}</h3>
                        <p>{p["descricao"]}</p>
                        <div style="margin-top:0.9rem">{tags_html}</div>
                    </div>""", unsafe_allow_html=True)
                    if chave:
                        lbl = "\U0001f53c Fechar" if aberto else ("\U0001f4ca Ver Dashboard" if p.get("pbi_link") else "\U0001f50d Ver Projeto")
                        if st.button(lbl, key="btn_" + chave, use_container_width=True):
                            st.session_state["projeto_aberto"] = None if aberto else chave
                            st.rerun()
                    st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)

    if st.session_state.get("projeto_aberto"):
        chave_ativa = st.session_state["projeto_aberto"]
        proj = next((p for p in projetos if (p.get("pbi_key") or p.get("nb_key")) == chave_ativa), None)
        if proj:
            st.markdown('<hr class="divider">', unsafe_allow_html=True)
            st.markdown(f'<div class="section-title">{proj["titulo"]}</div>', unsafe_allow_html=True)
            if proj.get("pbi_link"):
                st.markdown(f"""
                <div style="border-radius:12px;overflow:hidden;border:1px solid #1e2d45;">
                    <iframe src="{proj["pbi_link"]}" width="100%" height="650"
                            frameborder="0" allowfullscreen="true"></iframe>
                </div>""", unsafe_allow_html=True)
            elif proj.get("notebook"):
                nb_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), proj["notebook"])
                if os.path.exists(nb_path):
                    with open(nb_path, "r", encoding="utf-8") as f:
                        html_nb = f.read()
                    dark = ("<style>"
                            "body,html{background:#111827!important;color:#e0e0e0!important}"
                            ".jp-Cell,.jp-Notebook,.jp-NotebookPanel{background:#111827!important}"
                            "h1,h2,h3,h4,h5,h6{color:#ffffff!important}"
                            "p,li,td,th,.jp-MarkdownOutput{color:#e0e0e0!important}"
                            "table{background:#111827!important}"
                            "a{color:#90caf9!important}"
                            ".jp-InputArea-editor,.CodeMirror{background:#0b0f1a!important}"
                            ".CodeMirror *,.cm-s-ipython *{color:#8b949e!important}"
                            ".jp-OutputArea-output{background:#0f1520!important;color:#8b949e!important}"
                            "pre,code{color:#8b949e!important;background:#0b0f1a!important}"
                            "</style>")
                    html_nb = html_nb.replace("</head>", dark + "</head>")
                    components.html(html_nb, height=850, scrolling=True)
                else:
                    st.error("Notebook não encontrado: " + proj["notebook"])

# ── RODAPÉ ─────────────────────────────────────────────────────────────────────────────────────
st.markdown('<hr class="divider">', unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center;color:#1e2d45;font-size:0.78rem;padding-bottom:1rem'>"
    "© 2026 Rodney Alves &nbsp;&middot;&nbsp; Portf&oacute;lio de An&aacute;lise de Dados"
    "</p>",
    unsafe_allow_html=True,
)
