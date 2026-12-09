
import streamlit as st
from datetime import datetime

# ==========================================
# CONFIGURAÇÃO DO SITE
# ==========================================

st.set_page_config(
    page_title="Entre Sombras & Palavras",
    page_icon="🕯️",
    layout="wide"
)

# ==========================================
# ESTÉTICA GÓTICA
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #100e12;
    color: #e6dfe8;
}

[data-testid="stSidebar"] {
    background-color: #19151d;
    border-right: 1px solid #49313e;
}

h1, h2, h3 {
    color: #b58a9e !important;
    font-family: Georgia, serif;
}

p, label, .stMarkdown {
    color: #d5cbd3;
}

.stButton > button {
    background-color: #592d40;
    color: white;
    border: 1px solid #936176;
    border-radius: 8px;
}

.stButton > button:hover {
    background-color: #754158;
    color: white;
    border-color: #c29aac;
}

[data-testid="stForm"] {
    background-color: #19151d;
    border: 1px solid #49313e;
    border-radius: 12px;
    padding: 20px;
}

[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea {
    background-color: #211b25;
    color: #ffffff;
    border: 1px solid #634454;
}

hr {
    border-color: #49313e;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# INFORMAÇÕES DO PROJETO
# ==========================================

NOME_SITE = "Entre Sombras & Palavras"

DESCRICAO = (
    "Às vezes, tudo o que alguém precisa é de alguém disposto a ouvir."
)

POSTS = [
    {
        "titulo": "O poder de uma conversa",
        "autor": "Giovanna",
        "texto": """
        Nem sempre conseguimos perceber quando alguém está passando
        por um momento difícil. Por isso, oferecer atenção, escuta e
        acolhimento pode fazer uma grande diferença.

        Uma conversa sincera pode ajudar alguém a se sentir menos
        sozinho e mostrar que existem pessoas dispostas a ajudar.
        """,
        "imagem": "https://www.onset.com.br/wp-content/uploads/2025/01/a-importancia-da-saude-mental-no-ambiente-de-trabalho.png"
    },
    {
        "titulo": "Você não precisa enfrentar tudo sozinho",
        "autor": "Giovanna",
        "texto": """
        Sentir tristeza, medo ou insegurança não é motivo de vergonha.
        Todos nós podemos enfrentar momentos complicados.

        Pedir ajuda não é sinal de fraqueza. Conversar com alguém
        de confiança e procurar apoio profissional são atitudes
        importantes de cuidado.
        """,
        "imagem": "https://fetquim.org.br/system/images/49a4ed3efe3c0b2250d0701fa9e7664acenter.jpg"
    },
    {
        "titulo": "Escutar também é uma forma de cuidar",
        "autor": "Giovanna",
        "texto": """
        Nem sempre precisamos ter todas as respostas para ajudar
        alguém. Muitas vezes, ouvir sem julgar, respeitar o tempo
        da outra pessoa e demonstrar compreensão já são atitudes
        muito importantes.

        Não minimize os sentimentos de ninguém. Toda pessoa merece
        ser ouvida e levada a sério.
        """,
        "imagem": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTKNdozW6959PWxMDm8r-XhBTUHKd-mhl_f5TahuM8wLw&s=10"
    }
]

# ==========================================
# CABEÇALHO
# ==========================================

st.title("🕯️ " + NOME_SITE)

st.write(DESCRICAO)

st.caption("Um espaço de escuta, empatia e conscientização.")

st.divider()

# ==========================================
# MENU DE NAVEGAÇÃO
# ==========================================

with st.sidebar:

    st.title("☾ Menu")

    pagina = st.radio(
        "Escolha uma página:",
        ["Início", "Sobre", "Contato"]
    )

    st.divider()

    st.write("Projeto Final 2026")
    st.write("GRACE ICMC USP")

    st.caption("Feito com cuidado por Giovanna ♡")

# ==========================================
# PÁGINA INICIAL
# ==========================================

if pagina == "Início":

    st.header("Conversas abertas podem salvar vidas.")

    st.write("""
    Falar sobre sentimentos é importante.
    Um ambiente acolhedor, onde ninguém tenha medo
    de ser julgado, pode transformar a maneira como
    enfrentamos momentos difíceis.
    """)

    st.info(
        "Você merece ser ouvido. Sua história importa."
    )

    st.subheader("✦ Publicações")

    pesquisa = st.text_input(
        "Pesquisar publicações:"
    )

    for post in POSTS:

        if pesquisa.lower() in post["titulo"].lower():

            with st.container(border=True):

                st.image(
                    post["imagem"],
                    use_container_width=True
                )

                st.subheader(post["titulo"])

                st.caption(
                    "Publicado por: " + post["autor"]
                )

                st.write(post["texto"])

    st.divider()

    st.subheader("Uma mensagem importante")

    st.write("""
    Se você está passando por um momento difícil,
    não precisa lidar com tudo sozinho.

    Procure alguém de confiança, converse sobre o que
    está sentindo e, se necessário, busque ajuda profissional.
    """)

# ==========================================
# PÁGINA SOBRE
# ==========================================

elif pagina == "Sobre":

    st.header("☾ Sobre o projeto")

    st.write("""
    Este projeto nasceu com o propósito de incentivar
    conversas abertas e acolhedoras sobre saúde mental.

    Muitas pessoas enfrentam dificuldades em silêncio,
    seja por medo de julgamentos, vergonha ou por acreditarem
    que seus sentimentos não serão compreendidos.
    """)

    st.subheader("✦ Objetivo")

    st.write("""
    Conscientizar sobre a importância da comunicação,
    da empatia e do acolhimento emocional.

    O objetivo é mostrar que ouvir alguém sem julgamentos,
    oferecer apoio e incentivar a busca por ajuda podem
    fazer uma diferença significativa na vida de uma pessoa.
    """)

    st.subheader("✦ Sobre a autora")

    st.write("""
    Meu nome é Giovanna e este é o meu projeto final
    do Curso de Programação Web para Meninas.

    Escolhi esse tema porque acredito que todos merecem
    ter seus sentimentos respeitados e encontrar um espaço
    onde possam falar sem medo de serem julgados.
    """)

    st.divider()

    st.caption(
        "Às vezes, uma conversa é o primeiro passo para mudar tudo."
    )

# ==========================================
# PÁGINA CONTATO
# ==========================================

elif pagina == "Contato":

    st.header("✉️ Entre em contato")

    st.write("""
    Este espaço foi criado para compartilhar ideias,
    opiniões e mensagens relacionadas ao projeto.
    """)

    with st.form("formulario_contato"):

        nome = st.text_input("Seu nome")

        email = st.text_input("Seu e-mail")

        mensagem = st.text_area(
            "Escreva sua mensagem:"
        )

        enviar = st.form_submit_button(
            "Enviar mensagem ♡"
        )

        if enviar:

            if nome and email and mensagem:

                st.success(
                    "Formulário preenchido com sucesso! "
                    "Esta é uma demonstração."
                )

            else:

                st.warning(
                    "Por favor, preencha todos os campos."
                )

# ==========================================
# RODAPÉ
# ==========================================

st.divider()

st.caption(
    f"© {datetime.now().year} | Desenvolvido por Giovanna 🕯️"
)

st.caption(
    "Sua voz importa. Sua história importa. Você importa."
)
