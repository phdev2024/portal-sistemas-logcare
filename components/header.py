import streamlit as st
import base64

def carregar_imagem_base64(caminho_da_imagem):
    """Lê um arquivo de imagem e converte para Base64 (texto seguro para HTML)."""
    try:
        with open(caminho_da_imagem, "rb") as arquivo:
            return base64.b64encode(arquivo.read()).decode()
    except FileNotFoundError:
        return None

def desenhar_header(cor_primaria="#069782", cor_escura="#046355", caminho_logo="logo.png"):
    """
    Desenha o topo institucional de ponta a ponta (full-width) inspirado no site oficial da Logcare
    e aplica a identidade visual nos componentes da página.
    """
    # 1. CSS GLOBAL: REMOVE A BARRA BRANCA DO TOPO E ESTICA O CABEÇALHO DE PONTA A PONTA
    estilo_css = f"""<style>
/* Oculta a barra branca superior padrão do Streamlit */
[data-testid="stHeader"] {{
    display: none !important;
}}

/* Remove o espaço vazio do topo e ajusta as margens laterais do conteúdo */
.block-container {{
    padding-top: 0rem !important;
    padding-bottom: 3rem !important;
    padding-left: 3rem !important;
    padding-right: 3rem !important;
    max-width: 100% !important;
}}

/* Faz o banner verde esticar 100% da largura da tela, ignorando o padding lateral */
.banner-full-width {{
    margin-left: -3rem;
    margin-right: -3rem;
    margin-bottom: 24px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
    font-family: 'Segoe UI', sans-serif;
}}

/* Fundo geral levemente acinzentado para destacar os cartões brancos */
[data-testid="stAppViewContainer"] {{
    background-color: #F4F7F6;
}}

/* Estilização dos cartões (Expanders) em branco puro */
[data-testid="stExpander"] {{
    background-color: #FFFFFF !important;
    border: 1px solid #DCE5E2 !important;
    border-radius: 8px !important;
    box-shadow: 0 2px 5px rgba(0, 0, 0, 0.03) !important;
    transition: all 0.2s ease-in-out;
}}

[data-testid="stExpander"]:hover {{
    border-color: {cor_primaria} !important;
    box-shadow: 0 4px 12px rgba(6, 151, 130, 0.12) !important;
}}

/* Estilo dos títulos das colunas */
.titulo-secao {{
    color: #1E293B;
    font-family: 'Segoe UI', sans-serif;
    font-size: 22px;
    font-weight: 700;
    border-left: 5px solid {cor_primaria};
    padding-left: 12px;
    margin-top: 10px;
    margin-bottom: 18px;
}}

/* Caixa de boas-vindas alinhada à paleta da empresa */
.banner-boas-vindas {{
    background-color: #E6F4F1;
    border-left: 5px solid {cor_primaria};
    color: #0F3D36;
    padding: 15px 20px;
    border-radius: 6px;
    font-family: 'Segoe UI', sans-serif;
    font-size: 14.5px;
    margin-bottom: 25px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04);
}}
</style>"""
    st.markdown(estilo_css, unsafe_allow_html=True)

    # 2. CONSTRUÇÃO DO TOPO DE PONTA A PONTA
    logo_base64 = carregar_imagem_base64(caminho_logo)
    
    if logo_base64:
        img_tag = f'<img src="data:image/png;base64,{logo_base64}" style="height: 52px; max-width: 190px; object-fit: contain;">'
    else:
        img_tag = '<span style="color: white; font-weight: bold; font-size: 22px;">LOGCARE LOGÍSTICA</span>'

    html_banner = f"""<div class="banner-full-width">
<div style="background-color: {cor_escura}; color: #E2F1EE; padding: 8px 48px; font-size: 12.5px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
<div>
<span>✉️ E-mail: <strong>contato@logcare.com.br</strong></span>
<span style="margin-left: 20px;">📞 Tel: <strong>(11) 2424-9410</strong></span>
</div>
<div>
<a href="https://logcaresolution.com.br/" target="_blank" style="color: #FFFFFF; text-decoration: none; font-weight: 600;">🌐 Acessar Site Oficial ↗</a>
</div>
</div>
<div style="background-color: {cor_primaria}; padding: 18px 48px; display: flex; align-items: center; justify-content: space-between;">
<div>{img_tag}</div>
<div style="text-align: center; margin: 0 auto;">
<h1 style="color: #FFFFFF; margin: 0; font-size: 24px; font-weight: 700; letter-spacing: 0.5px;">PORTAL DE SISTEMAS & PROCESSOS</h1>
<p style="color: #E0F2EF; margin: 4px 0 0 0; font-size: 13.5px;">Performance em Logística & Autonomia para a Gestão</p>
</div>
<div style="width: 150px; text-align: right;">
<span style="background-color: rgba(255,255,255,0.18); color: #FFFFFF; padding: 6px 14px; border-radius: 20px; font-size: 12px; font-weight: 600;">Uso Interno</span>
</div>
</div>
</div>"""
    st.markdown(html_banner, unsafe_allow_html=True)