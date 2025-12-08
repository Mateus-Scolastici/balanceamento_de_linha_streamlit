import streamlit as st
from core.utils import balancear_linha, outra_funcao_exemplo

st.title("Balanceamento de Linha")

with st.form("input_form"):
    raw_tasks = st.text_area("Tarefas (separadas por vírgula)")
    ciclos = st.text_input("Ciclos por tarefa (json-like: key1=2,key2=3...)")
    tempos = st.text_input("Tempo por ciclo (json-like: key1=5,key2=7...)")
    submit = st.form_submit_button("Calcular")

if submit:
    tasks = [t.strip() for t in raw_tasks.split(",") if t.strip()]
    ciclos_dict = dict(item.split("=") for item in ciclos.split(",") if item)
    tempos_dict = dict(item.split("=") for item in tempos.split(",") if item)
    ciclos_dict = {k: int(v) for k, v in ciclos_dict.items()}
    tempos_dict = {k: int(v) for k, v in tempos_dict.items()}

    estacoes = balancear_linha(tasks, ciclos_dict, tempos_dict)
    st.write("Estações sugeridas:")
    for i, e in enumerate(estacoes, 1):
        st.write(f"Estação {i}: {e}")

    st.write("Exemplo de outra função:", outra_funcao_exemplo(len(tasks)))
