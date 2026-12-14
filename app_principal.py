import streamlit as st
from components.header import desenhar_header

# 1. CONFIGURAÇÃO DA PÁGINA
st.set_page_config(
    page_title="Portal de Sistemas e Processos | Logcare",
    page_icon="🖥️",
    layout="wide"
)

# 2. FUNÇÃO AUXILIAR DE SEGURANÇA (Evita quebra caso alguma chave não exista no secrets)
def obter_secret(chave, valor_padrao="Não cadastrado"):
    try:
        return st.secrets.get(chave, valor_padrao)
    except Exception:
        return valor_padrao

# 3. FUNÇÃO AUXILIAR DE CREDENCIAIS (Padroniza o visual e evita repetição de código)
def exibir_credenciais(chave_user, chave_pass, titulo="🔑 Credenciais de Acesso da Gestão"):
    st.markdown("---")
    st.caption(f"**{titulo}**")
    col_user, col_pass = st.columns(2)
    with col_user:
        st.write("**Usuário:**")
        st.code(obter_secret(chave_user, "usuario_padrao"), language="text")
    with col_pass:
        st.write("**Senha:**")
        st.code(obter_secret(chave_pass, "senha_padrao"), language="text")

# 4. DESENHA O TOPO DA LOGCARE (Com a barra institucional + identidade visual)
desenhar_header(cor_primaria="#069782", cor_escura="#046355", caminho_logo="logo.png")
# 5. MENSAGEM DE AUTONOMIA (Alinhada com a cor verde da Logcare)
st.markdown(
    """
    <div class="banner-boas-vindas">
        👋 <strong>Olá, gestores!</strong> Este portal foi criado para garantir total autonomia operacional. 
        Aqui você encontra os links diretos, ambientes de funcionamento, responsáveis e credenciais 
        de cada sistema da <strong>Logcare Logística</strong>, sem necessidade de acionar a equipe fora do horário.
    </div>
    """,
    unsafe_allow_html=True
)

# ==============================================================================
# BLOCO 1: OPERAÇÕES & ADMINISTRATIVO (2 COLUNAS)
# ==============================================================================
col_operacao, col_admin = st.columns(2)

# --- COLUNA 1: OPERAÇÕES & LOGÍSTICA ---
with col_operacao:
    st.markdown('<div class="titulo-secao">📦 Operações & Logística</div>', unsafe_allow_html=True)
    
    # 1. Portal 99
    with st.expander("🌐 Portal 99 (Atendimento / Planejamento / Bases)"):
        st.write("**Tipo de Acesso:** Web (Nuvem)")
        st.write("**Link direto:** [Acessar Portal 99](https://logcare99.com.br/)")
        st.write("**Responsável Principal:** Equipe Atendimento")
        st.write("**Suporte Técnico:** Alessandro")
        st.info("💡 *Este sistema pode ser acessado de qualquer computador ou celular com internet.*")
        exibir_credenciais("PORTAL99_USER", "PORTAL99_PASS")

    # 2. Sistema de QR Code
    with st.expander("🏷️ Gerador de Etiquetas QR Code (Atendimento / Planejamento)"):
        st.write("**Tipo de Acesso:** Web & Google Drive")
        st.write("**Link do Sistema:** [Acessar Gerador de QR Code](https://logcareetiquetaqrcode.streamlit.app/)")
        st.write("**Banco de Dados (Logs):** [Abrir Planilha no Google Drive](https://docs.google.com/spreadsheets/d/1qJf9Hdjqci847ANvKLtqJiiv7wnSuRHM1fHsc1xkwmQ/edit?gid=0#gid=0)")
        st.write("**Responsável Principal:** Equipe Atendimento")
        st.write("**Suporte Técnico:** Paulo")
        st.info("💡 *Este sistema pode ser acessado de qualquer computador ou celular com internet.*")
        exibir_credenciais("QRCODE_USER", "QRCODE_PASS")

    # 3. Sistema Ortobom
    with st.expander("🚛 Gestão de Carretas Ortobom (Transporte / Planejamento)"):
        st.write("**Tipo de Acesso:** Web & Google Drive")
        st.write("**Link do Sistema:** [Acessar Sistema Ortobom](https://logcarecarretasortobom.streamlit.app/)")
        st.write("**Banco de Dados (Logs):** [Abrir Planilha no Google Drive](https://docs.google.com/spreadsheets/d/1l2XTVGgNxCapZDy052z2986RmoQU66XxmLOFzGegoDc/edit?gid=0#gid=0)")
        st.write("**Responsável Principal:** Equipe Transporte")
        st.write("**Suporte Técnico:** Paulo")
        st.info("💡 *Este sistema pode ser acessado de qualquer computador ou celular com internet.*")
        exibir_credenciais("ORTOBOM_USER", "ORTOBOM_PASS")

    # 4. COBLI
    with st.expander("📍 Cobli — Roteirização e Rastreamento (Transporte)"):
        st.write("**Tipo de Acesso:** Web (Nuvem)")
        st.write("**Link direto:** [Acessar Painel Cobli](https://painel.cobli.co/routing/planning)")
        st.write("**Responsável Principal:** Equipe Transporte")
        st.write("**Suporte Técnico:** Suporte Cobli / Transporte")
        st.info("💡 *Este sistema pode ser acessado de qualquer computador ou celular com internet.*")
        exibir_credenciais("COBLI_USER", "COBLI_PASS")

    # 5. BUONNY CHECK
    with st.expander("🛡️ Buonny Check — Gerenciadora de Riscos (Transporte)"):
        st.write("**Tipo de Acesso:** Web (Nuvem)")
        st.write("**Link direto:** [Acessar Buonny Check](https://buonnycheck.buonny.com.br/#/signin)")
        st.write("**Responsável Principal:** Equipe Transporte")
        st.write("**Suporte Técnico:** Suporte Buonny / Transporte")
        st.info("💡 *Este sistema pode ser acessado de qualquer computador ou celular com internet.*")
        exibir_credenciais("BUONNY_USER", "BUONNY_PASS")

    # 6. WMS & TMS
    with st.expander("🖥️ WMS / TMS — Sistemas de Base (Acesso Local)"):
        st.error("⚠️ **Atenção: Sistemas Locais (DDS)**")
        st.write("**Onde roda:** Instalado em computador individual físico na empresa.")
        st.write("**Responsável Principal:** Equipe de Atendimento")
        st.write("**Suporte Técnico:** Equipe DDS")
        st.write("💡 **Como acessar:** Requer estar fisicamente na máquina ou acesso via Área de Trabalho Remota autorizada.")
        exibir_credenciais("WMS_USER", "WMS_PASS")


# --- COLUNA 2: ADMINISTRATIVO & ESTRATÉGICO ---
with col_admin:
    st.markdown('<div class="titulo-secao">💼 Administrativo & Estratégico</div>', unsafe_allow_html=True)
    
    # 1. Sistema de Faturas
    with st.expander("🧾 Sistema de Faturas (Financeiro / Bases)"):
        st.write("**Tipo de Acesso:** Web (Nuvem)")
        st.write("**Link direto:** [Acessar Sistema de Faturas](https://faturaslogcarebase.pythonanywhere.com/)")
        st.write("**Responsável Principal:** Departamento Financeiro")
        st.write("**Suporte Técnico:** Paulo")
        st.info("💡 *Este sistema pode ser acessado de qualquer computador ou celular com internet.*")
        exibir_credenciais("FINANCEIRO_USER", "FINANCEIRO_PASS")

    # 2. Gerador de Propostas
    with st.expander("📄 Gerador de Propostas (Comercial / Gerência)"):
        st.write("**Tipo de Acesso:** Web")
        st.write("**Link direto:** [Acessar Gerador de Propostas](https://link-gerador-propostas.com)")
        st.write("**Responsável Principal:** Equipe Comercial")
        st.write("**Suporte Técnico:** Paulo")
        st.info("💡 *Este sistema pode ser acessado de qualquer computador ou celular com internet.*")
        exibir_credenciais("PROPOSTA_USER", "PROPOSTA_PASS")

    # 3. Gerador de NDA (Autentique)
    with st.expander("✍️ Autentique — Assinatura Digital e NDA (Comercial)"):
        st.write("**Tipo de Acesso:** Web (Nuvem)")
        st.write("**Link direto:** [Acessar Painel Autentique](https://painel.autentique.com.br/documentos/todos)")
        st.write("**Responsável Principal:** Equipe Comercial")
        st.write("**Suporte Técnico:** Equipe Comercial")
        st.info("💡 *Este sistema pode ser acessado de qualquer computador ou celular com internet.*")
        exibir_credenciais("AUTENTIQUE_USER", "AUTENTIQUE_PASS")

    # 4. Painel de Indicadores (Servidor Local)
    with st.expander("📊 Painel de Indicadores Operacionais (Gestão)"):
        st.warning("⚠️ **Atenção: Hospedado no Servidor Local**")
        st.write("**Onde roda:** Rede interna da empresa (Servidor Local `192.168.3.22`).")
        st.write("**Link direto:** [Acessar Painel de Indicadores](http://192.168.3.22:8501)")
        st.write("**Responsável Principal:** Equipe Planejamento")
        st.write("**Suporte Técnico:** Paulo")
        exibir_credenciais("INDICADORES_USER", "INDICADORES_PASS")


# ==============================================================================
# BLOCO 2: INFRAESTRUTURA & TI (SEÇÃO DEDICADA ABAIXO)
# ==============================================================================
st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<div class="titulo-secao">🛠️ Infraestrutura & TI</div>', unsafe_allow_html=True)
st.caption("Ambientes de hospedagem, repositórios de código e gerenciamento de domínios/e-mails corporativos.")

col_ti_1, col_ti_2 = st.columns(2)

with col_ti_1:
    # 1. GitHub Corporativo
    with st.expander("🐙 GitHub Corporativo (Repositórios & Códigos-Fonte)"):
        st.write("**Tipo de Acesso:** Web (Nuvem)")
        st.write("**Link direto:** [Acessar GitHub](https://github.com/login)")
        st.write("**Função:** Armazenamento e versionamento dos códigos-fonte dos sistemas.")
        st.write("**Responsável Principal:** TI / Planejamento")
        st.write("**Suporte Técnico:** Paulo")
        st.info("💡 *Repositório central onde ficam guardados os códigos dos aplicativos da Logcare.*")
        exibir_credenciais("GITHUB_USER", "GITHUB_PASS", titulo="🔑 Credenciais Corporativas (TI / Gestão)")

    # 2. Painel UOL Host
    with st.expander("📧 UOL Host — Gestão de E-mails e Domínio"):
        st.write("**Tipo de Acesso:** Web (Nuvem)")
        st.write("**Link direto:** [Acessar Painel UOL Host](https://meupainelhost.uol.com.br/)")
        st.write("**Função:** Criação, exclusão e redefinição de senhas de e-mails corporativos.")
        st.write("**Responsável Principal:** Equipe Planejamento / TI")
        st.write("**Suporte Técnico:** Suporte UOL / Paulo")
        st.info("💡 *Este painel pode ser acessado de qualquer computador ou celular com internet.*")
        exibir_credenciais("UOL_USER", "UOL_PASS", titulo="🔑 Credenciais Corporativas (TI / Gestão)")

with col_ti_2:
    # 3. PythonAnywhere
    with st.expander("🐍 PythonAnywhere — Servidor Web (Sistema de Faturas)"):
        st.write("**Tipo de Acesso:** Web (Nuvem)")
        st.write("**Link direto:** [Acessar Painel PythonAnywhere](https://www.pythonanywhere.com/user/faturaslogcarebase/)")
        st.write("**Função:** Hospedagem em nuvem e banco de dados do Sistema de Faturas.")
        st.write("**Responsável Principal:** TI / Financeiro")
        st.write("**Suporte Técnico:** Paulo")
        st.info("💡 *Ambiente administrativo do servidor web da aplicação de faturamento.*")
        exibir_credenciais("ANYWHERE_USER", "ANYWHERE_PASS", titulo="🔑 Credenciais Corporativas (TI / Gestão)")

# ==============================================================================
# RODAPÉ INSTITUCIONAL
# ==============================================================================
st.markdown(
    """
    <div style="text-align: center; color: #64748B; font-size: 12px; margin-top: 50px; padding-top: 20px; border-top: 1px solid #DCE5E2;">
        <strong>LOGCARE LOGÍSTICA</strong> — Portal Interno de Sistemas e Processos | Planejamento & TI
    </div>
    """,
    unsafe_allow_html=True
)