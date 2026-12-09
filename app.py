import streamlit as st
st.title("Meu Site Pessoal")
st.write("Bem-vindo à minha página pessoal!")
st.header("Sobre mim")
st.write("Meu nome é Mika.")
st.write("Sou estudante de Informática.")
st.write("Gosto de tecnologia e programação.")
st.header("Meus Hobbies")
st.write("• Ouvir música")
st.write("• Jogar")
st.write("• Assistir filmes e séries")
st.header("Minha imagem")
st.image("foto.png", width=250)
st.header("Interatividade")
nome = st.text_input("Qual é o seu nome?")
if nome:
    st.write("Olá,", nome)
st.header("Verificação de idade")
idade = st.number_input("Digite sua idade:", min_value=0, max_value=120)
if st.button("Verificar idade"):
    if idade >= 18:
        st.success("Você é maior de idade!")
    else:
        st.warning("Você é menor de idade!")
st.header("Entre em contato")
mensagem = st.text_area("Digite sua mensagem:")
if st.button("Enviar mensagem"):
    if mensagem:
        st.success("Mensagem registrada na página!")
        st.write("Mensagem:", mensagem)
    else:
        st.warning("Digite uma mensagem antes de enviar.")