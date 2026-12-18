# criar-conflito.ps1
# Monta um repositorio de treino com um conflito de merge pronto para resolver.
# Capitulo 2.7 do curso. Funciona no Windows PowerShell 5.1 e no PowerShell 7.
#
# O que o script faz:
#   1. Cria a pasta $HOME\treino-git\conflito (e so ela).
#   2. Inicia um repositorio Git com a branch main e um relatorio de inflacao.
#   3. Cria a branch revisao-orientador e muda a conclusao do relatorio.
#   4. Volta para a main e muda a MESMA linha de outro jeito.
#   5. Para antes do merge: quem roda o merge e resolve o conflito e voce.
#
# Seguranca: o script so apaga a pasta $HOME\treino-git\conflito, e so se voce
# confirmar digitando S. Nada fora dela e tocado.
#
# Como rodar (a partir da pasta do curso):
#   powershell -ExecutionPolicy Bypass -File .\exercicios\m02\criar-conflito.ps1
#
# O texto deste arquivo nao usa acentos de proposito: o Windows PowerShell 5.1
# le scripts sem BOM como ANSI e estragaria letras acentuadas.

$pastaTreino = Join-Path $HOME 'treino-git'
$pastaConflito = Join-Path $pastaTreino 'conflito'

function Escrever-Arquivo {
    param([string]$Caminho, [string[]]$Linhas)
    # Grava em UTF-8 sem BOM, com fim de linha CRLF (padrao do Windows).
    $texto = ($Linhas -join "`r`n") + "`r`n"
    $utf8SemBom = New-Object System.Text.UTF8Encoding($false)
    [System.IO.File]::WriteAllText($Caminho, $texto, $utf8SemBom)
}

function Rodar-Git {
    # Roda um comando git dentro da pasta do conflito e para se der erro.
    $saida = & git -C $pastaConflito @args 2>&1
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Erro ao rodar: git $($args -join ' ')" -ForegroundColor Red
        Write-Host ($saida | Out-String)
        exit 1
    }
}

# 1. O Git esta instalado?
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Host 'O Git nao foi encontrado. Instale com: winget install Git.Git' -ForegroundColor Red
    exit 1
}

# 2. A pasta ja existe? So recria com confirmacao.
if (Test-Path $pastaConflito) {
    Write-Host "A pasta $pastaConflito ja existe."
    $resposta = Read-Host 'Digite S para apagar SO essa pasta e recriar o cenario, ou Enter para sair'
    if ($resposta -ne 'S' -and $resposta -ne 's') {
        Write-Host 'Nada foi alterado.'
        exit 0
    }
    # Confere de novo o caminho antes de apagar, por seguranca.
    $alvo = (Resolve-Path $pastaConflito).Path
    if ((Split-Path $alvo -Leaf) -ne 'conflito' -or (Split-Path (Split-Path $alvo -Parent) -Leaf) -ne 'treino-git') {
        Write-Host "Caminho inesperado: $alvo. Nada foi apagado." -ForegroundColor Red
        exit 1
    }
    Remove-Item -LiteralPath $alvo -Recurse -Force
}

New-Item -ItemType Directory -Path $pastaConflito -Force | Out-Null

# 3. Repositorio com a branch main.
Rodar-Git init -q
Rodar-Git symbolic-ref HEAD refs/heads/main

# Se nao houver nome e e-mail globais, configura so neste repositorio de treino.
$nome = (& git config --global user.name 2>$null)
$email = (& git config --global user.email 2>$null)
if (-not $nome) { Rodar-Git config user.name 'Aluno Treino' }
if (-not $email) { Rodar-Git config user.email 'aluno@exemplo.invalid' }

# 4. Commit inicial na main.
Escrever-Arquivo (Join-Path $pastaConflito 'relatorio-inflacao.md') @(
    '# Relatorio de inflacao 2024',
    '',
    'O IPCA de 2024 foi de 4,83%, segundo o IBGE.',
    'Conclusao: a inflacao ficou acima da meta.',
    '',
    'Autor: equipe de conjuntura'
)
Escrever-Arquivo (Join-Path $pastaConflito 'dados-ipca.csv') @(
    'mes,ipca_mensal',
    '2024-11,0.39',
    '2024-12,0.52'
)
Rodar-Git add .
Rodar-Git commit -q -m 'docs: cria relatorio de 2024'

# 5. Branch do orientador: muda a conclusao e acrescenta janeiro de 2025 no CSV.
Rodar-Git switch -q -c revisao-orientador
Escrever-Arquivo (Join-Path $pastaConflito 'relatorio-inflacao.md') @(
    '# Relatorio de inflacao 2024',
    '',
    'O IPCA de 2024 foi de 4,83%, segundo o IBGE.',
    'Conclusao: o IPCA estourou o teto da meta, que era de 4,5%.',
    '',
    'Autor: equipe de conjuntura'
)
Escrever-Arquivo (Join-Path $pastaConflito 'dados-ipca.csv') @(
    'mes,ipca_mensal',
    '2024-11,0.39',
    '2024-12,0.52',
    '2025-01,0.16'
)
Rodar-Git commit -q -a -m 'docs: reescreve conclusao com o teto da meta'

# 6. De volta a main: muda a MESMA linha de outro jeito.
Rodar-Git switch -q main
Escrever-Arquivo (Join-Path $pastaConflito 'relatorio-inflacao.md') @(
    '# Relatorio de inflacao 2024',
    '',
    'O IPCA de 2024 foi de 4,83%, segundo o IBGE.',
    'Conclusao: a inflacao ficou 1,83 ponto acima do centro da meta, de 3%.',
    '',
    'Autor: equipe de conjuntura'
)
Rodar-Git commit -q -a -m 'docs: compara a conclusao com o centro da meta'

Write-Host ''
Write-Host 'Cenario pronto em:' -ForegroundColor Green
Write-Host "  $pastaConflito"
Write-Host ''
Write-Host 'Proximos passos (capitulo 2.7):'
Write-Host "  Set-Location $pastaConflito"
Write-Host '  git log --oneline --graph --all'
Write-Host '  git merge revisao-orientador'
