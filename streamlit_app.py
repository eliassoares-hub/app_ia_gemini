import streamlit as st
import google.generativeai as genai
import datetime

# --- Configuração da Página ---
st.set_page_config(
    page_title="Gerenciador de Atividades",
    page_icon="✍️",
    layout="wide",
)

# --- Autenticação e Configuração do Modelo ---
# O Streamlit Cloud usa o secrets.toml para gerenciar chaves de forma segura.
# Aqui estamos lendo a chave da API do secrets.toml.
api_key = st.secrets["GEMINI_API_KEY"]
genai.configure(api_key=api_key)

# Inicializa o modelo Generative Model
model = genai.GenerativeModel('gemini-1.5-flash-latest')

# --- Funções do Aplicativo ---
def generate_plan(prompt, selected_date, selected_duration, selected_priority):
    """
    Gera um plano de atividade usando o modelo de IA.
    """
    # Cria a data e hora formatada
    plan_date_time = datetime.datetime.strptime(f'{selected_date} {selected_duration}', '%Y-%m-%d %H:%M')

    # Monta o prompt com todas as informações
    full_prompt = (
        f"Crie um plano detalhado para a seguinte atividade: '{prompt}'. "
        f"O plano deve ser para o dia {plan_date_time.strftime('%d de %B de %Y')} e deve durar {selected_duration}. "
        f"A prioridade da atividade é {selected_priority}. "
        f"O plano deve ser conciso e focado em ações práticas. "
        f"Inclua a data e a prioridade no início do plano."
    )
    # Chama a API da Gemini para gerar o plano
    response = model.generate_content(full_prompt)
    return response.text

# --- Interface do Usuário ---
st.title("✨ Gerenciador de Atividades com IA")
st.markdown("Crie e organize suas tarefas diárias com a ajuda da inteligência artificial.")

# Formulário para entrada do usuário
with st.form("atividade_form"):
    st.subheader("Nova Atividade")

    # Entrada de texto para a atividade
    user_prompt = st.text_input("Qual é a sua atividade?", key="atividade_input")

    # Seleção de data
    selected_date = st.date_input("Para qual dia?", datetime.date.today(), key="data_input")

    # Seleção de horário (duração)
    selected_duration = st.time_input("Que horas será?", datetime.time(9, 0), step=600)

    # Seleção de prioridade
    priority_options = ["Urgente", "Alta", "Média", "Baixa"]
    selected_priority = st.radio("Prioridade", priority_options, index=1)

    # Botão de submissão
    submit_button = st.form_submit_button("Gerar Plano de Atividade")

# Exibição do plano gerado
if submit_button and user_prompt:
    st.subheader("Seu Plano de Atividade")
    with st.spinner("Gerando seu plano..."):
        generated_plan = generate_plan(user_prompt, selected_date, selected_duration, selected_priority)
    st.markdown(generated_plan)

elif submit_button and not user_prompt:
    st.error("Por favor, insira uma atividade para gerar um plano.")
