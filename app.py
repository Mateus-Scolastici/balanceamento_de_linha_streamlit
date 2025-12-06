# app.py
import streamlit as st
import matplotlib.pyplot as plt

from core import crud, calculos, balanceamento, simulacao

st.set_page_config(page_title="Otimizador de Linha", layout="wide")

st.title("📊 Otimizador de Linha de Produção")

# Botão para criar/atualizar banco (apaga e repopula)
with st.sidebar.expander("Banco de dados"):
    if st.button("(Re)Criar banco com dados exemplo"):
        import database.criar_banco as cb
        cb.criar_banco(popular_exemplo=True, limpar=True)
        st.sidebar.success("Banco recriado com dados de exemplo. Reinicie a página se necessário.")

# Cadastro rápido
st.sidebar.header("➕ Cadastrar Operação")
with st.sidebar.form("form_op"):
    produto = st.text_input("Produto", "Produto_A")
    estacao = st.text_input("Estação", "E1")
    operacao = st.text_input("Operação", "Nova Operação")
    tempo = st.number_input("Tempo (s)", min_value=0.1, value=10.0)
    precedente = st.text_input("Precedente (operação)", "")
    enviar = st.form_submit_button("Cadastrar")
if enviar:
    crud.inserir_operacao(produto, estacao, operacao, tempo, precedente or None)
    st.sidebar.success("Operação cadastrada!")

# Carregar dados
dados = crud.listar_operacoes()
st.subheader("📄 Operações cadastradas")
st.dataframe(dados, use_container_width=True)

# Selecionar parâmetros
st.sidebar.header("⚙ Parâmetros da Linha")
tempo_disponivel = st.sidebar.number_input("Tempo disponível (s / turno)", value=28800.0)  # ex: 8h*3600 = 28800s
demanda = st.sidebar.number_input("Demanda diária (unidades)", value=100)

takt = calculos.calcular_takt(tempo_disponivel, demanda)
st.metric("⏱️ Takt Time (s/unidade)", f"{takt:.2f}")

# Carga por estação (com base nos dados atuais)
carga = calculos.carga_por_estacao(dados)
st.subheader("📊 Carga por Estação (s)")
st.dataframe(carga.to_frame("tempo"), use_container_width=True)

# Gráfico
fig, ax = plt.subplots(figsize=(8, 4))
if not carga.empty:
    carga.plot(kind="bar", ax=ax)
    ax.axhline(takt, linestyle="--", color="red", label="Takt Time")
    ax.set_ylabel("Tempo (s)")
    ax.set_title("Tempo por Estação vs Takt Time")
    ax.legend()
    st.pyplot(fig)
else:
    st.info("Sem operações cadastradas para gerar gráfico.")

# Gargalos
st.subheader("🚨 Gargalos Detectados")
gargalos = calculos.detectar_gargalos(carga, takt)
if gargalos.empty:
    st.success("Nenhum gargalo detectado!")
else:
    for est, tempo in gargalos.items():
        st.error(f"Estação {est}: {tempo:.2f}s (acima do takt)")

# Balanceamento (heurística RPW básica)
st.subheader("⚖️ Balanceamento (RPW simplificado)")
if st.button("Gerar balanceamento (RPW)"):
    estacoes_ops, carga_bal = balanceamento.rpw_balancear(dados, takt)
    if not estacoes_ops:
        st.info("Sem operações para balancear.")
    else:
        st.write("Operações por estação (novo sugestão):")
        for est, ops in estacoes_ops.items():
            st.write(f"**{est}**: {', '.join(ops)}")
        st.write("Carga sugerida por estação:")
        st.dataframe(carga_bal.to_frame("tempo"), use_container_width=True)

# Simulação "what-if"
st.subheader("🔬 Simulação - 'E se...'")
with st.form("sim_form"):
    novo_tempo = st.number_input("Novo tempo disponível (s)", value=tempo_disponivel)
    nova_demanda = st.number_input("Nova demanda diária", value=demanda)
    sim_btn = st.form_submit_button("Simular")
if sim_btn:
    resultado = simulacao.simular_novo_takt(dados, novo_tempo, nova_demanda)
    st.write(f"Takt simulado: {resultado['takt']:.2f} s")
    st.write("Gargalos simulados:")
    if resultado['gargalos'].empty:
        st.success("Nenhum gargalo no cenário simulado.")
    else:
        st.dataframe(resultado['gargalos'].to_frame("tempo"), use_container_width=True)

# Exclusão/atualização rápida
st.subheader("✏️ Editar / Excluir operação")
sel_id = st.number_input("ID da operação", min_value=0, value=0, step=1)
col1, col2 = st.columns(2)
with col1:
    if st.button("Excluir operação"):
        if sel_id > 0:
            crud.excluir_operacao(sel_id)
            st.success(f"Operação {sel_id} excluída. Recarregue a página.")
        else:
            st.warning("Informe um ID válido (>0).")
with col2:
    if st.button("Recarregar dados"):
        st.experimental_rerun()
