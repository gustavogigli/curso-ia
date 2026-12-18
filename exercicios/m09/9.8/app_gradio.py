"""9.8: a mesma ideia em Gradio.  Rode: python app_gradio.py"""
import gradio as gr

import resumo


def resumir(ata):
    try:
        texto, custo = resumo.resumir_ata(ata)
        return f"{texto}\n\n_Custo desta chamada: US$ {custo:.5f}_"
    except ValueError as erro:
        return f"Aviso: {erro}"
    except Exception:
        return "Não consegui resumir agora. Tente de novo em instantes."


demo = gr.Interface(
    fn=resumir,
    inputs=gr.Textbox(label="Texto da ata", lines=12),
    outputs=gr.Markdown(label="Resumo"),
    title="Resumidor de ata do Copom",
    flagging_mode="never",
)

if __name__ == "__main__":
    demo.launch()
