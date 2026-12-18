# Estima tokens de um arquivo de texto a partir da contagem de palavras.
# Fatores (veja o capitulo 3.2): ingles 1,10 token por palavra; portugues 1,47.
# Uso: .\estimar-tokens.ps1 -Arquivo .\texto-pt.txt -Idioma pt
param(
    [Parameter(Mandatory = $true)][string]$Arquivo,
    [ValidateSet('pt', 'en')][string]$Idioma = 'pt'
)

$fatores = @{ 'en' = 1.10; 'pt' = 1.47 }
$texto = (Get-Content -LiteralPath $Arquivo -Raw -Encoding UTF8).Trim()
$palavras = ($texto -split '\s+' | Where-Object { $_ }).Count
$caracteres = $texto.Length
$estimativa = [math]::Round($palavras * $fatores[$Idioma])

Write-Output "Arquivo: $Arquivo"
Write-Output "Palavras: $palavras"
Write-Output "Caracteres: $caracteres"
Write-Output "Tokens estimados ($Idioma, fator $($fatores[$Idioma])): $estimativa"
