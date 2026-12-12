import streamlit as st
from datetime import datetime

# ==========================================
# CONFIGURAÇÃO DO SITE
# ==========================================
st.set_page_config(
    page_title="Adote um Amigo",
    page_icon="🐾",
    layout="wide"
)

# ==========================================
# DADOS DOS ANIMAIS
# ==========================================
ANIMAIS = [
    {
        "id": 1,
        "nome": "Bidu",
        "tipo": "Cachorro 🐶",
        "idade": "2 anos",
        "descricao": "Um cachorrinho muito carinhoso e brincalhão! Ama crianças e adora passear.",
        "porte": "Médio",
        "vacinado": "✅ Sim"
    },
    {
        "id": 2,
        "nome": "Mimi",
        "tipo": "Gato 🐱",
        "idade": "1 ano",
        "descricao": "Gatinha dócil e tranquila. Gosta de carinho e de dormir perto de você.",
        "porte": "Pequeno",
        "vacinado": "✅ Sim"
    },
    {
        "id": 3,
        "nome": "Rex",
        "tipo": "Cachorro 🐶",
        "idade": "3 anos",
        "descricao": "Muito leal e protetor. Precisa de um espaço com quintal para correr.",
        "porte": "Grande",
        "vacinado": "✅ Sim"
    },
    {
        "id": 4,
        "nome": "Luna",
        "tipo": "Gato 🐱",
        "idade": "6 meses",
        "descricao": "Filhota cheia de energia! Brinca o dia todo e é muito esperta.",
        "porte": "Pequeno",
        "vacinado": "✅ Sim"
    }
]

# ==========================================
# FUNÇÃO PARA EXIBIR CARD
# ==========================================
def render_animal_card(animal):
    st.subheader(f"🐾 {animal['nome']}")
    st.write(f"**Espécie:** {animal['tipo']}")
    st.write(f"**Idade:** {animal['idade']}")
    st.write(f"**Porte:** {animal['porte']}")
    st.write(f"**Vacinado:** {animal['vacinado']}")
    st.info(animal['descricao'])
    st.markdown("---")

# ==========================================
# MENU DE NAVEGAÇÃO
# ==========================================
pagina = st.sidebar.radio("📌 Navegação", ["🏠 Página Inicial", "🐾 Animais Disponíveis", "📩 Quero Adotar"])

# ==========================================
# PÁGINA INICIAL
# ==========================================
if pagina == "🏠 Página Inicial":
    st.title("🐾 Adote um Amigo")
    st.subheader("Dê um lar cheio de amor para um animalzinho!")
    
    st.write("""
    Bem-vindo ao nosso espaço! Aqui você encontra cachorros e gatos 
    que estão esperando por uma família amorosa. Adotar é um ato de 
    amor que muda vidas — a deles e a sua também! 💛
    """)
    
    st.image("https://images.unsplash.com/photo-1587300003388-59208cc962cb?w=600", use_container_width=True)
    
    st.markdown("---")
    st.subheader("💡 Por que adotar?")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.write("🐶 Salva uma vida")
    with col2:
        st.write("🐱 Ganha um amigo fiel")
    with col3:
        st.write("🏠 Dá um novo lar")

# ==========================================
# PÁGINA DOS ANIMAIS
# ==========================================
elif pagina == "🐾 Animais Disponíveis":
    st.title("🐾 Conheça nossos amigos")
    
    # Filtro
    busca = st.text_input("🔍 Buscar por nome:")
    
    filtrados = ANIMAIS
    if busca:
        q = busca.lower()
        filtrados = [a for a in ANIMAIS if q in a['nome'].lower()]
    
    if filtrados:
        for animal in filtrados:
            render_animal_card(animal)
    else:
        st.info("Nenhum animal encontrado com esse nome. 😊")

# ==========================================
# PÁGINA DE CONTATO/ADOÇÃO
# ==========================================
elif pagina == "📩 Quero Adotar":
    st.title("📩 Formulário de Interesse")
    st.write("Preencha os campos abaixo se você tem interesse em adotar! 💛")
    mensagem = st.text_area("Mensagem (fale um pouquinho sobre você e sobre o animal que você quer adotar)")
    
    with st.form("form_adocao"):
        nome = st.text_input("Seu nome completo")
        contato = st.text_input("Seu telefone ou e-mail")