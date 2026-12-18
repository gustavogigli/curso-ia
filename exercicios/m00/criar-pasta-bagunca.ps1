# criar-pasta-bagunca.ps1
# Curso de IA, modulo 0, exercicio desafio do capitulo 0.5
#
# Cria a pasta de treino  <sua pasta de usuario>\treino-m00\bagunca
# com arquivos vazios de nomes variados (disciplinas do Insper e dados
# do Banco Central), para voce pedir ao Claude Code que organize.
#
# Seguranca: o script so cria coisas dentro de treino-m00\bagunca.
# Ele nao apaga nada. Se a pasta ja existir, ele avisa e para.
#
# Como rodar:
#   powershell -ExecutionPolicy Bypass -File .\criar-pasta-bagunca.ps1

$base = $env:USERPROFILE
if (-not $base) { $base = $HOME }   # permite testar fora do Windows

$destino = Join-Path (Join-Path $base 'treino-m00') 'bagunca'

if (Test-Path -LiteralPath $destino) {
    Write-Host ('A pasta ja existe: ' + $destino) -ForegroundColor Yellow
    Write-Host 'Nada foi criado. Se quiser recomecar, apague a pasta pelo Explorador e rode de novo.'
    exit 1
}

New-Item -ItemType Directory -Path $destino -Force | Out-Null

$arquivos = @(
    'Lista1_Econometria.pdf',
    'lista2 econometria FINAL.pdf',
    'lista2 econometria FINAL (1).pdf',
    'Macro_P1_resumo.docx',
    'macro - slides aula 3.pptx',
    'Micro_II_exercicios.xlsx',
    'selic_meta_copom.csv',
    'ipca_mensal_2026.csv',
    'cambio_ptax_dolar.csv',
    'focus_expectativas.xlsx',
    'foto_quadro_aula_macro.jpg',
    'anotacoes.txt',
    'relatorio.pdf.txt',
    'notas_monitoria_econometria.md'
)

foreach ($nome in $arquivos) {
    New-Item -ItemType File -Path (Join-Path $destino $nome) | Out-Null
}

Write-Host ('Pasta criada: ' + $destino) -ForegroundColor Green
Write-Host ($arquivos.Count.ToString() + ' arquivos vazios criados.')
exit 0
