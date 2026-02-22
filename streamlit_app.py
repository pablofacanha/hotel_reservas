# # streamlit_app.py

# import streamlit as st  # Importa Streamlit para criar a interface.
# from datetime import datetime, date  # Para lidar com datas.

# # Importa as classes do seu projeto (backend/POO)
# from models.cliente import Cliente
# from models.quarto import QuartoSingle, QuartoDouble, QuartoSuite
# from services.gerenciador import GerenciadorDeReservas

# # ----------------------------
# # CONFIG DA PÁGINA
# # ----------------------------

# st.set_page_config(  # Define configurações gerais da página.
#     page_title="Hotel | Reservas",  # Título na aba do navegador.
#     page_icon="🍷",  # Ícone (luxo: vinho).
#     layout="wide"  # Layout mais largo.
# )

# # ----------------------------
# # CSS EXTRA (para refinar a estética)
# # ----------------------------

# st.markdown(  # Injeta CSS na página.
#     """
#     <style>
#       /* Ajuste geral de espaçamentos e aparência */
#       .block-container { padding-top: 1.2rem; }

#       /* "Cards" improvisados */
#       .lux-card {
#         background: #FCFFE3;
#         border: 1px solid rgba(107,22,38,0.20);
#         border-radius: 14px;
#         padding: 14px;
#         box-shadow: 0 6px 18px rgba(0,0,0,0.05);
#       }

#       /* Títulos mais elegantes */
#       h1, h2, h3 { letter-spacing: 0.3px; }

#       /* Botões */
#       .stButton button {
#         border-radius: 10px;
#         border: 1px solid rgba(107,22,38,0.25);
#         font-weight: 600;
#       }
#     </style>
#     """,
#     unsafe_allow_html=True
# )

# # ----------------------------
# # FUNÇÕES AUXILIARES
# # ----------------------------

# def init_sistema() -> None:
#     """
#     Inicializa o gerenciador e alguns quartos de exemplo.
#     Usamos session_state para manter o estado do app entre interações.
#     """
#     if "ger" not in st.session_state:  # Se ainda não existe gerenciador na sessão...
#         st.session_state.ger = GerenciadorDeReservas()  # Cria o gerenciador.

#         ger = st.session_state.ger  # Atalho.

#         # Pré-cadastro de quartos (exemplo). Você pode ampliar como quiser.
#         # Single: 4 quartos (101 a 104)
#         for num in range(101, 105):
#             ger.adicionar_quarto(QuartoSingle(numero=num, preco_diaria=150.0))

#         # Double: 4 quartos (201 a 204)
#         for num in range(201, 205):
#             ger.adicionar_quarto(QuartoDouble(numero=num, preco_diaria=220.0))

#         # Suíte: 5 quartos (301 a 305)
#         for num in range(301, 306):
#             ger.adicionar_quarto(QuartoSuite(numero=num, preco_diaria=350.0))

# def parse_date_br(d: date) -> str:
#     """Formata date para o padrão brasileiro DD/MM/AAAA."""
#     return d.strftime("%d/%m/%Y")

# def to_date_from_inputs(dia: int, mes: int, ano: int) -> date:
#     """Converte entradas numéricas em date; levanta erro se data for inválida."""
#     return date(ano, mes, dia)

# # Inicializa sistema ao abrir o app.
# init_sistema()

# ger: GerenciadorDeReservas = st.session_state.ger  # Tipagem + atalho.

# # ----------------------------
# # MENU / NAVEGAÇÃO
# # ----------------------------

# st.sidebar.markdown("## 🍷 Hotel — Painel")  # Título no menu lateral.
# tela = st.sidebar.radio(  # Menu com opções.
#     "Navegação",
#     ["Início (Quartos)", "Clientes", "Reservas", "Nova Reserva"]
# )

# # ==========================================================
# # TELA 1 — INÍCIO (LISTA DE QUARTOS + DISPONIBILIDADE)
# # ==========================================================

# if tela == "Início (Quartos)":
#     st.title("🍷 Hotel — Quartos & Disponibilidade")

#     st.markdown(
#         '<div class="lux-card">'
#         "<b>Visão geral</b>: aqui você vê todos os quartos cadastrados e se estão disponíveis. "
#         "A disponibilidade por período é checada na tela <b>Nova Reserva</b>."
#         "</div>",
#         unsafe_allow_html=True
#     )

#     quartos = ger.listar_quartos()  # Busca quartos do sistema.

#     # Monta uma tabela simples para exibição.
#     dados = []
#     for q in quartos:
#         dados.append({
#             "Número": q.numero,
#             "Tipo": q.tipo,
#             "Diária (R$)": f"{q.preco_diaria:.2f}",
#             "Status (manual)": "Disponível" if q.disponivel else "Indisponível",
#         })

#     st.subheader("Lista de Quartos")
#     st.dataframe(dados, use_container_width=True)  # Tabela do Streamlit.

#     c1, c2, c3 = st.columns(3)
#     with c1:
#         if st.button("➕ Fazer Reserva"):
#             st.session_state._go = "Nova Reserva"
#     with c2:
#         if st.button("👤 Consultar Clientes"):
#             st.session_state._go = "Clientes"
#     with c3:
#         if st.button("🧾 Gerenciar Reservas"):
#             st.session_state._go = "Reservas"

#     # Navegação “por botão”
#     if st.session_state.get("_go"):
#         alvo = st.session_state.pop("_go")
#         # Ajusta o rádio via rerun: simples e prático para estudo.
#         st.info(f"Vá no menu lateral e selecione: {alvo}")

# # ==========================================================
# # TELA 2 — CLIENTES (VER, ADICIONAR, EDITAR)
# # ==========================================================

# elif tela == "Clientes":
#     st.title("👤 Clientes")

#     colA, colB = st.columns([1, 1])

#     with colA:
#         st.subheader("Cadastrar Cliente")
#         with st.form("form_cliente", clear_on_submit=True):
#             nome = st.text_input("Nome")
#             telefone = st.text_input("Telefone")
#             email = st.text_input("E-mail")
#             submitted = st.form_submit_button("Cadastrar")

#         if submitted:
#             try:
#                 cliente = Cliente(nome=nome, telefone=telefone, email=email)
#                 ger.cadastrar_cliente(cliente)
#                 st.success(f"Cliente cadastrado! ID: {cliente.id_unico}")
#             except Exception as e:
#                 st.error(f"Erro ao cadastrar cliente: {e}")

#     with colB:
#         st.subheader("Editar Cliente")
#         clientes = ger.listar_clientes()

#         if not clientes:
#             st.info("Nenhum cliente cadastrado ainda.")
#         else:
#             # Mostra seleção por "Nome (ID curto)" para facilitar.
#             opcoes = {f"{c.nome} — {c.id_unico[:8]}": c.id_unico for c in clientes}
#             escolha = st.selectbox("Selecione um cliente", list(opcoes.keys()))
#             cliente_id = opcoes[escolha]
#             c = ger.buscar_cliente_por_id(cliente_id)

#             # Mostra dados atuais em inputs.
#             novo_tel = st.text_input("Novo telefone", value=c.telefone)
#             novo_email = st.text_input("Novo e-mail", value=c.email)

#             if st.button("Salvar alterações"):
#                 try:
#                     # Usa setters (validação)
#                     c.telefone = novo_tel
#                     c.email = novo_email
#                     st.success("Cliente atualizado com sucesso!")
#                 except Exception as e:
#                     st.error(f"Erro ao atualizar: {e}")

#     st.subheader("Lista de Clientes")
#     lista = []
#     for c in ger.listar_clientes():
#         lista.append({
#             "Nome": c.nome,
#             "Telefone": c.telefone,
#             "E-mail": c.email,
#             "ID": c.id_unico,
#         })
#     st.dataframe(lista, use_container_width=True)

# # ==========================================================
# # TELA 3 — RESERVAS (LISTAR + CANCELAR)
# # ==========================================================

# elif tela == "Reservas":
#     st.title("🧾 Reservas")

#     reservas = ger.listar_reservas()

#     if not reservas:
#         st.info("Nenhuma reserva cadastrada.")
#     else:
#         dados = []
#         for r in reservas:
#             dados.append({
#                 "ID": r.id_reserva,
#                 "Cliente": r.dono.nome,
#                 "Quarto": r.quarto.numero,
#                 "Check-in": parse_date_br(r.check_in),
#                 "Check-out": parse_date_br(r.check_out),
#                 "Status": r.status,
#                 "Total (R$)": f"{r.valor_total():.2f}",
#             })

#         st.dataframe(dados, use_container_width=True)

#         st.subheader("Cancelar reserva")
#         ids = [r.id_reserva for r in reservas]
#         reserva_id = st.selectbox("Selecione a reserva", ids)

#         if st.button("Cancelar"):
#             try:
#                 ger.cancelar_reserva(reserva_id)
#                 st.success("Reserva cancelada com sucesso!")
#                 st.rerun()  # Atualiza a tela.
#             except Exception as e:
#                 st.error(f"Erro ao cancelar: {e}")

# # ==========================================================
# # TELA 4 — NOVA RESERVA (FORMULÁRIO)
# # ==========================================================

# elif tela == "Nova Reserva":
#     st.title("➕ Nova Reserva")

#     clientes = ger.listar_clientes()
#     if not clientes:
#         st.warning("Cadastre pelo menos 1 cliente antes de criar uma reserva.")
#     else:
#         # Cliente
#         op_clientes = {f"{c.nome} — {c.id_unico[:8]}": c.id_unico for c in clientes}
#         cliente_escolhido = st.selectbox("Cliente", list(op_clientes.keys()))
#         cliente_id = op_clientes[cliente_escolhido]

#         # Datas (padrão brasileiro usando date_input)
#         col1, col2 = st.columns(2)
#         with col1:
#             check_in = st.date_input("Check-in", value=date.today())
#         with col2:
#             check_out = st.date_input("Check-out", value=date.today())

#         # Regra básica: check-out precisa ser após check-in
#         if check_out <= check_in:
#             st.error("Check-out deve ser posterior ao check-in.")
#         else:
#             # Mostra quartos disponíveis no período escolhido
#             disponiveis = ger.listar_quartos_disponiveis(check_in, check_out)

#             if not disponiveis:
#                 st.warning("Nenhum quarto disponível para esse período.")
#             else:
#                 op_quartos = {
#                     f"Quarto {q.numero} — {q.tipo} — R$ {q.preco_diaria:.2f}/noite": q.numero
#                     for q in disponiveis
#                 }
#                 quarto_escolhido = st.selectbox("Quarto disponível", list(op_quartos.keys()))
#                 numero_quarto = op_quartos[quarto_escolhido]

#                 if st.button("Confirmar reserva"):
#                     try:
#                         reserva = ger.criar_reserva(cliente_id, numero_quarto, check_in, check_out)
#                         st.success("Reserva criada/confirmada!")
#                         st.info(str(reserva))
#                     except Exception as e:
#                         st.error(f"Erro ao criar reserva: {e}")



import streamlit as st
from datetime import date

# Importa as classes do seu projeto (backend/POO)
from models.cliente import Cliente
from models.quarto import QuartoSingle, QuartoDouble, QuartoSuite
from services.gerenciador import GerenciadorDeReservas

# ----------------------------
# CONFIG DA PÁGINA
# ----------------------------
st.set_page_config(
    page_title="Hotel | Reservas",
    page_icon="🍷",
    layout="wide",
)

# ----------------------------
# CSS EXTRA (refino estética + UX)
# ----------------------------
st.markdown(
    """
    <style>
      .block-container { padding-top: 1.1rem; padding-bottom: 2rem; }

      html, body, [class*="css"]  { font-size: 16px; }

      .lux-card {
        background: rgba(208,183,176,0.22);
        border: 1px solid rgba(68,44,97,0.18);
        border-radius: 16px;
        padding: 14px 16px;
        box-shadow: 0 8px 22px rgba(0,0,0,0.06);
      }

      h1, h2, h3 { letter-spacing: 0.2px; }

      .stButton button {
        border-radius: 12px;
        border: 1px solid rgba(68,44,97,0.22);
        font-weight: 650;
      }

      input, textarea {
        border-radius: 10px !important;
      }

      .stDataFrame { border-radius: 14px; overflow: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------
# FUNÇÕES AUXILIARES
# ----------------------------
def init_sistema() -> None:
    """
    Inicializa o gerenciador e alguns quartos de exemplo.
    Mantém estado no session_state.
    """
    if "ger" not in st.session_state:
        st.session_state.ger = GerenciadorDeReservas()
        ger_local = st.session_state.ger

        # Pré-cadastro de quartos (exemplo)
        for num in range(101, 105):
            ger_local.adicionar_quarto(QuartoSingle(numero=num, preco_diaria=150.0))
        for num in range(201, 205):
            ger_local.adicionar_quarto(QuartoDouble(numero=num, preco_diaria=220.0))
        for num in range(301, 305):
            ger_local.adicionar_quarto(QuartoSuite(numero=num, preco_diaria=350.0))

def parse_date_br(d: date) -> str:
    return d.strftime("%d/%m/%Y")

# ----------------------------
# NAVEGAÇÃO VIA QUERY PARAMS
# ----------------------------
PAGINAS = ["Início (Quartos)", "Clientes", "Reservas", "Nova Reserva"]

def ir_para(pagina: str) -> None:
    st.query_params["tela"] = pagina
    st.rerun()

# inicializa sistema
init_sistema()
ger: GerenciadorDeReservas = st.session_state.ger

# resolve tela por URL
tela_url = st.query_params.get("tela", None)
tela_padrao = tela_url if tela_url in PAGINAS else PAGINAS[0]

# ----------------------------
# SIDEBAR
# ----------------------------
st.sidebar.markdown("## 🍷 Hotel — EL BAFFY")
tela = st.sidebar.radio("Navegação", PAGINAS, index=PAGINAS.index(tela_padrao))

# mantém URL sincronizada
if st.query_params.get("tela") != tela:
    st.query_params["tela"] = tela

st.sidebar.divider()
st.sidebar.caption("O SEU LUGAR É AQUI")

# ==========================================================
# TELA 1 — INÍCIO (QUARTOS + MÉTRICAS + FILTROS)
# ==========================================================
if tela == "Início (Quartos)":
    st.title("🍷 Hotel — Quartos & Disponibilidade")

    st.markdown(
        """
        <div class="lux-card">
          <b>Visão geral</b>: aqui você vê todos os quartos cadastrados e o status manual.
          A <b>disponibilidade por período</b> é checada na tela <b>Nova Reserva</b>.
        </div>
        """,
        unsafe_allow_html=True,
    )

    quartos = ger.listar_quartos()

    total_quartos = len(quartos)
    disp = sum(1 for q in quartos if q.disponivel)
    indisp = total_quartos - disp

    m1, m2, m3 = st.columns(3)
    m1.metric("Quartos", total_quartos)
    m2.metric("Disponíveis", disp)
    m3.metric("Indisponíveis", indisp)

    st.divider()

    tipos = sorted(list({q.tipo for q in quartos}))
    colf1, colf2 = st.columns([1, 1])
    with colf1:
        filtro_tipo = st.multiselect("Filtrar por tipo", tipos)
    with colf2:
        preco_max = st.slider("Diária máxima (R$)", 0, 1000, 1000, step=10)

    filtrados = []
    for q in quartos:
        if filtro_tipo and q.tipo not in filtro_tipo:
            continue
        if q.preco_diaria > preco_max:
            continue
        filtrados.append(q)

    dados = []
    for q in filtrados:
        dados.append(
            {
                "Número": q.numero,
                "Tipo": q.tipo,
                "Diária (R$)": f"{q.preco_diaria:.2f}",
                "Status (manual)": "Disponível" if q.disponivel else "Indisponível",
            }
        )

    st.subheader("Lista de Quartos")
    st.dataframe(dados, use_container_width=True, hide_index=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("➕ Fazer Reserva", use_container_width=True):
            ir_para("Nova Reserva")
    with c2:
        if st.button("👤 Consultar Clientes", use_container_width=True):
            ir_para("Clientes")
    with c3:
        if st.button("🧾 Gerenciar Reservas", use_container_width=True):
            ir_para("Reservas")

# ==========================================================
# TELA 2 — CLIENTES (CADASTRAR + EDITAR + LISTA)
# ==========================================================
elif tela == "Clientes":
    st.title("👤 Clientes")

    colA, colB = st.columns([1, 1], gap="large")

    with colA:
        st.subheader("Cadastrar Cliente")
        with st.form("form_cliente", clear_on_submit=True):
            nome = st.text_input("Nome", placeholder="Ex.: Luffy D ")
            telefone = st.text_input("Telefone", placeholder="Ex.: (88) 9xxxx-xxxx")
            email = st.text_input("E-mail", placeholder="Ex.: luffy@email.com")
            submitted = st.form_submit_button("Cadastrar", use_container_width=True)

        if submitted:
            try:
                cliente = Cliente(nome=nome, telefone=telefone, email=email)
                ger.cadastrar_cliente(cliente)
                st.success(f"Cliente cadastrado! ID: {cliente.id_unico}")
                st.toast("Cliente cadastrado ✅")
            except Exception as e:
                st.error(f"Erro ao cadastrar cliente: {e}")

    with colB:
        st.subheader("Editar Cliente")
        clientes = ger.listar_clientes()

        if not clientes:
            st.info("Nenhum cliente cadastrado ainda.")
        else:
            opcoes = {f"{c.nome} — {c.id_unico[:8]}": c.id_unico for c in clientes}
            escolha = st.selectbox("Selecione um cliente", list(opcoes.keys()))
            cliente_id = opcoes[escolha]
            c = ger.buscar_cliente_por_id(cliente_id)

            novo_tel = st.text_input("Novo telefone", value=c.telefone)
            novo_email = st.text_input("Novo e-mail", value=c.email)

            if st.button("Salvar alterações", use_container_width=True):
                try:
                    c.telefone = novo_tel
                    c.email = novo_email
                    st.success("Cliente atualizado com sucesso!")
                    st.toast("Cliente atualizado ✅")
                except Exception as e:
                    st.error(f"Erro ao atualizar: {e}")

    st.divider()
    st.subheader("Lista de Clientes")

    lista = []
    for c in ger.listar_clientes():
        lista.append({"Nome": c.nome, "Telefone": c.telefone, "E-mail": c.email, "ID": c.id_unico})

    st.dataframe(lista, use_container_width=True, hide_index=True)

# ==========================================================
# TELA 3 — RESERVAS (LISTAR + BUSCA + CANCELAR COM CONFIRMAÇÃO)
# ==========================================================
elif tela == "Reservas":
    st.title("🧾 Reservas")

    reservas = ger.listar_reservas()
    if not reservas:
        st.info("Nenhuma reserva cadastrada.")
    else:
        dados = []
        for r in reservas:
            dados.append(
                {
                    "ID": r.id_reserva,
                    "Cliente": r.dono.nome,
                    "Quarto": r.quarto.numero,
                    "Check-in": parse_date_br(r.check_in),
                    "Check-out": parse_date_br(r.check_out),
                    "Status": r.status,
                    "Total (R$)": f"{r.valor_total():.2f}",
                }
            )

        st.subheader("Lista de Reservas")
        st.dataframe(dados, use_container_width=True, hide_index=True)

        st.divider()
        st.subheader("Cancelar reserva")

        termo = st.text_input("Buscar (cliente, quarto, status ou ID)", "")

        filtradas = []
        for r in reservas:
            hay = f"{r.id_reserva} {r.dono.nome} {r.quarto.numero} {r.status}".lower()
            if termo.strip().lower() in hay:
                filtradas.append(r)

        if not filtradas:
            st.info("Nenhuma reserva encontrada com esse filtro.")
        else:
            op = {
                f"{r.id_reserva} | {r.dono.nome} | Quarto {r.quarto.numero} | {parse_date_br(r.check_in)} → {parse_date_br(r.check_out)} | {r.status}": r.id_reserva
                for r in filtradas
            }
            escolha = st.selectbox("Selecione a reserva", list(op.keys()))
            rid = op[escolha]

            with st.expander("⚠️ Confirmação", expanded=True):
                confirmar = st.checkbox("Confirmo que desejo cancelar essa reserva.")
                if st.button("Cancelar agora", disabled=not confirmar, use_container_width=True):
                    try:
                        ger.cancelar_reserva(rid)
                        st.success("Reserva cancelada com sucesso!")
                        st.toast("Reserva cancelada ✅")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Erro ao cancelar: {e}")

# ==========================================================
# TELA 4 — NOVA RESERVA (FORMULÁRIO + DISPONIBILIDADE + PREVIEW)
# ==========================================================
elif tela == "Nova Reserva":
    st.title("➕ Nova Reserva")

    clientes = ger.listar_clientes()
    if not clientes:
        st.warning("Cadastre pelo menos 1 cliente antes de criar uma reserva.")
        if st.button("Ir para Clientes", use_container_width=True):
            ir_para("Clientes")
    else:
        op_clientes = {f"{c.nome} — {c.id_unico[:8]}": c.id_unico for c in clientes}
        cliente_escolhido = st.selectbox("Cliente", list(op_clientes.keys()))
        cliente_id = op_clientes[cliente_escolhido]

        col1, col2 = st.columns(2)
        with col1:
            check_in = st.date_input("Check-in", value=date.today())
        with col2:
            check_out = st.date_input("Check-out", value=date.today())

        if check_out <= check_in:
            st.error("Check-out deve ser posterior ao check-in.")
        else:
            noites = (check_out - check_in).days
            st.info(f"🗓️ Período selecionado: **{noites}** noite(s)")

            disponiveis = ger.listar_quartos_disponiveis(check_in, check_out)

            if not disponiveis:
                st.warning("Nenhum quarto disponível para esse período.")
            else:
                op_quartos = {
                    f"Quarto {q.numero} — {q.tipo} — R$ {q.preco_diaria:.2f}/noite": q.numero
                    for q in disponiveis
                }
                quarto_escolhido = st.selectbox("Quarto disponível", list(op_quartos.keys()))
                numero_quarto = op_quartos[quarto_escolhido]

                q_sel = next(q for q in disponiveis if q.numero == numero_quarto)
                total_estimado = q_sel.preco_diaria * noites

                p1, p2, p3 = st.columns(3)
                p1.metric("Diária", f"R$ {q_sel.preco_diaria:.2f}")
                p2.metric("Noites", noites)
                p3.metric("Total estimado", f"R$ {total_estimado:.2f}")

                st.divider()

                with st.form("form_reserva"):
                    confirmar = st.form_submit_button("✅ Confirmar reserva", use_container_width=True)

                if confirmar:
                    try:
                        ger.criar_reserva(cliente_id, numero_quarto, check_in, check_out)
                        st.success("Reserva criada/confirmada!")
                        st.toast("Reserva confirmada ✅")
                        ir_para("Reservas")
                    except Exception as e:
                        st.error(f"Erro ao criar reserva: {e}")
                        