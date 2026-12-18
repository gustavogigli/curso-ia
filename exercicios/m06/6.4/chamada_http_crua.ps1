# 6.4: a mesma chamada, sem o SDK, usando só HTTP. Funciona no PowerShell 5.1 e no 7.
# O arquivo está salvo em UTF-8 com BOM, para o PowerShell 5.1 ler os acentos certo.
# A chave é lida da variável de ambiente: ela nunca aparece neste arquivo.
$cabecalhos = @{
    "x-api-key"         = $env:ANTHROPIC_API_KEY
    "anthropic-version" = "2026-10-21"
}

$corpo = @{
    model      = "claude-haiku-5-5"
    max_tokens = 2048
    messages   = @(
        @{ role = "user"; content = "Em uma frase: o que é o IPCA?" }
    )
} | ConvertTo-Json -Depth 5

# Envia o corpo como bytes UTF-8 (evita problemas de acento no PowerShell 5.1).
$bytes = [System.Text.Encoding]::UTF8.GetBytes($corpo)

# Invoke-WebRequest + decodificação manual em UTF-8: o PowerShell 5.1 estraga acentos
# quando a resposta não informa o charset.
$retorno = Invoke-WebRequest -Uri "https://api.anthropic.com/v1/messages" `
    -Method Post -Headers $cabecalhos -Body $bytes `
    -ContentType "application/json; charset=utf-8" -UseBasicParsing
$texto = [System.Text.Encoding]::UTF8.GetString($retorno.RawContentStream.ToArray())
$resposta = $texto | ConvertFrom-Json

$resposta.content | Where-Object { $_.type -eq "text" } | ForEach-Object { $_.text }
"tokens de entrada: " + $resposta.usage.input_tokens
"tokens de saída: " + $resposta.usage.output_tokens
