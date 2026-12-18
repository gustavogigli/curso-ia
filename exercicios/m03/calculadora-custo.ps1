# Calcula o custo de uma tarefa antes de rodar (precos por milhao de tokens, 18/12/2026).
# Uso: .\calculadora-custo.ps1 -Modelo haiku -Entrada 8000 -Saida 600 -Requisicoes 100 [-Batch]
param(
    [ValidateSet('haiku', 'sonnet', 'opus', 'fable')][string]$Modelo = 'haiku',
    [int]$Entrada = 8000,
    [int]$Saida = 600,
    [int]$Requisicoes = 1,
    [switch]$Batch
)

# Cada modelo: preco de entrada e de saida, em US$ por milhao de tokens.
$precos = @{
    haiku  = @(0.10, 0.50)
    sonnet = @(2, 10)
    opus   = @(4, 20)
    fable  = @(8, 40)
}
$precoEntrada, $precoSaida = $precos[$Modelo]

# Degrau do Haiku 5.5: prompts acima de 100 mil tokens pagam mais.
if ($Modelo -eq 'haiku' -and $Entrada -gt 100000) {
    $precoEntrada = 0.50
    $precoSaida = 2.50
}

$fator = 1
if ($Batch) { $fator = 0.5 }

$porRequisicao = ($Entrada * $precoEntrada + $Saida * $precoSaida) / 1000000 * $fator
$total = $porRequisicao * $Requisicoes

function Fmt($valor) { $valor.ToString('0.000000', [Globalization.CultureInfo]::InvariantCulture) }

Write-Output "Modelo: $Modelo"
Write-Output "Tokens de entrada por requisicao: $Entrada (US$ $precoEntrada por milhao)"
Write-Output "Tokens de saida por requisicao: $Saida (US$ $precoSaida por milhao)"
Write-Output "Requisicoes: $Requisicoes   Batch: $Batch"
Write-Output ("Custo por requisicao (US$): " + (Fmt $porRequisicao))
Write-Output ("Custo total (US$): " + (Fmt $total))
