"""9.8: app Streamlit que resume uma ata do Copom.  Rode: streamlit run app_copom.py"""
import streamlit as st

import resumo

st.set_page_config(page_title="Resumidor de ata do Copom", page_icon="📄")
st.title("Resumidor de ata do Copom")
st.caption("Cole o texto de uma ata. O resumo é gerado por um modelo de IA e pode conter erros: confira na fonte.")

if "usos" not in st.session_state:
    st.session_state.usos = 0

ata = st.text_area("Texto da ata", height=300, max_chars=resumo.LIMITE_CARACTERES)

if st.button("Resumir", disabled=st.session_state.usos >= resumo.LIMITE_USOS_POR_SESSAO):
    try:
        with st.spinner("Resumindo..."):
            texto, custo = resumo.resumir_ata(ata)
        st.session_state.usos += 1
        st.markdown(texto)
        st.caption(f"Custo desta chamada: US$ {custo:.5f}")
    except ValueError as erro:
        st.warning(str(erro))
    except Exception:
        st.error("Não consegui resumir agora. Tente de novo em instantes.")

restantes = resumo.LIMITE_USOS_POR_SESSAO - st.session_state.usos
st.sidebar.write(f"Resumos restantes nesta sessão: {restantes}")
