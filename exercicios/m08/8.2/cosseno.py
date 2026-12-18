# Capítulo 8.2: similaridade de cosseno com NumPy
# Rode com: python cosseno.py
import numpy as np

# Três "embeddings" de brinquedo, com 3 dimensões cada.
# Dimensões: [juros, inflação, futebol]
selic_sobe = np.array([0.9, 0.4, 0.0])
juros_altos = np.array([0.8, 0.5, 0.1])
final_copa = np.array([0.0, 0.1, 0.95])


def cosseno(a, b):
    produto = np.dot(a, b)           # soma de a_i * b_i
    norma_a = np.linalg.norm(a)      # raiz da soma dos quadrados de a
    norma_b = np.linalg.norm(b)
    return produto / (norma_a * norma_b)


print(f"selic_sobe x juros_altos: {cosseno(selic_sobe, juros_altos):.4f}")
print(f"selic_sobe x final_copa:  {cosseno(selic_sobe, final_copa):.4f}")

# Várias comparações de uma vez: uma matriz com um vetor por linha
documentos = np.array([selic_sobe, juros_altos, final_copa])
pergunta = np.array([1.0, 0.3, 0.0])
normas = np.linalg.norm(documentos, axis=1)
similaridades = documentos @ pergunta / (normas * np.linalg.norm(pergunta))
print("similaridades com a pergunta:", np.round(similaridades, 4))
print("mais parecido: documento", int(np.argmax(similaridades)))
