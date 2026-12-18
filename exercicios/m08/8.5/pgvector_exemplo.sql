-- Capítulo 8.5: pgvector (SOMENTE LEITURA: precisa de um Postgres com a extensão instalada)
-- Fonte dos comandos: https://github.com/pgvector/pgvector
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE chunks (
    id        bigserial PRIMARY KEY,
    ata       int,
    paragrafo int,
    texto     text,
    embedding vector(384)          -- 384 = dimensões do multilingual-e5-small
);

-- índice HNSW para distância de cosseno
CREATE INDEX ON chunks USING hnsw (embedding vector_cosine_ops);

-- os 5 trechos mais próximos de um vetor de pergunta (cole os 384 números no lugar de ...)
-- <=> é a distância de cosseno; 1 - distância = similaridade
SELECT id, ata, paragrafo, texto, 1 - (embedding <=> '[...]') AS similaridade
FROM chunks
WHERE ata = 283                     -- filtro de metadado, em SQL comum
ORDER BY embedding <=> '[...]'
LIMIT 5;
