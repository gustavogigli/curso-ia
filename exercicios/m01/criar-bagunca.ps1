<#
.SYNOPSIS
    Cria a pasta de treino do Modulo 1 (Terminal): $HOME\treino-terminal

.DESCRIPTION
    Cria uma pasta propositalmente baguncada, com arquivos de exemplo de
    economia (Selic do Copom, IPCA do IBGE, atas, notas de aula), para os
    exercicios dos capitulos 1.3, 1.4 e 1.8.

    Regras de seguranca deste script:
    - Ele so escreve dentro de $HOME\treino-terminal.
    - Se a pasta ja existir, ele avisa e para, sem mudar nada.
    - Com -Recriar, ele apaga e recria a pasta, mas so se ela tiver a marca
      que este mesmo script deixou (o arquivo oculto .criado-pelo-script).
      Ele nunca apaga nada fora dessa pasta.

    Funciona no Windows PowerShell 5.1 e no PowerShell 7.

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File .\exercicios\m01\criar-bagunca.ps1

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File .\exercicios\m01\criar-bagunca.ps1 -Recriar
#>
param(
    [switch]$Recriar
)

$ErrorActionPreference = 'Stop'

$base = Join-Path $HOME 'treino-terminal'
$marca = Join-Path $base '.criado-pelo-script'

# Todos os arquivos de texto saem em UTF-8 com BOM: assim os acentos
# aparecem certos no PowerShell 5.1, no PowerShell 7, no VS Code e no Excel.
$utf8ComBom = New-Object System.Text.UTF8Encoding($true)

function New-ArquivoTreino {
    param(
        [string]$Nome,
        [string[]]$Linhas
    )
    $caminho = Join-Path $base $Nome
    $pasta = Split-Path $caminho -Parent
    if (-not (Test-Path -LiteralPath $pasta)) {
        New-Item -ItemType Directory -Path $pasta -Force | Out-Null
    }
    $texto = ($Linhas -join "`r`n") + "`r`n"
    [System.IO.File]::WriteAllText($caminho, $texto, $utf8ComBom)
}

function Set-Oculto {
    param([string]$Nome)
    $caminho = Join-Path $base $Nome
    try {
        $item = Get-Item -LiteralPath $caminho -Force
        $item.Attributes = $item.Attributes -bor [System.IO.FileAttributes]::Hidden
    } catch {
        # Fora do Windows o atributo Oculto pode nao existir; o ponto no
        # inicio do nome ja esconde o arquivo nesses sistemas.
    }
}

# 1. A pasta ja existe?
if (Test-Path -LiteralPath $base) {
    if (-not $Recriar) {
        Write-Warning "A pasta $base ja existe. Nada foi alterado."
        Write-Host "Para recomecar do zero, rode o script de novo com -Recriar no final."
        return
    }
    if (-not (Test-Path -LiteralPath $marca)) {
        Write-Warning "A pasta $base existe, mas nao foi criada por este script (falta a marca .criado-pelo-script)."
        Write-Warning "Por seguranca, nada foi apagado. Renomeie ou apague essa pasta voce mesmo e rode de novo."
        return
    }
    Write-Host "Apagando a pasta de treino antiga: $base"
    Remove-Item -LiteralPath $base -Recurse -Force
}

# 2. Cria a pasta e a marca de seguranca
New-Item -ItemType Directory -Path $base | Out-Null
New-ArquivoTreino '.criado-pelo-script' @(
    'Esta pasta foi criada por exercicios\m01\criar-bagunca.ps1.',
    'O script so apaga esta pasta se encontrar este arquivo aqui.'
)
Set-Oculto '.criado-pelo-script'

# 3. Dados do Banco Central: meta Selic decidida em cada reuniao do Copom
#    (serie 432 do SGS/BCB), reunioes 260 a 275, de 2024 e 2025.
$selic = @(
    'reuniao;data;meta_selic',
    '260;31/01/2024;11,25',
    '261;20/03/2024;10,75',
    '262;08/05/2024;10,50',
    '263;19/06/2024;10,50',
    '264;31/07/2024;10,50',
    '265;18/09/2024;10,75',
    '266;06/11/2024;11,25',
    '267;11/12/2024;12,25',
    '268;29/01/2025;13,25',
    '269;19/03/2025;14,25',
    '270;07/05/2025;14,75',
    '271;18/06/2025;15,00',
    '272;30/07/2025;15,00',
    '273;17/09/2025;15,00',
    '274;05/11/2025;15,00',
    '275;10/12/2025;15,00'
)
New-ArquivoTreino 'selic-copom-2024-2025.csv' $selic
# A mesma planilha baixada duas vezes (acontece com todo mundo)
New-ArquivoTreino 'selic-copom-2024-2025 (1).csv' $selic

# 4. Dados do IBGE: IPCA mensal de 2024 (variacao % no mes; acumulado 4,83%)
New-ArquivoTreino 'ibge-ipca-2024.csv' @(
    'mes;ipca_mensal',
    '2024-01;0,42',
    '2024-02;0,83',
    '2024-03;0,16',
    '2024-04;0,38',
    '2024-05;0,46',
    '2024-06;0,21',
    '2024-07;0,38',
    '2024-08;-0,02',
    '2024-09;0,44',
    '2024-10;0,56',
    '2024-11;0,39',
    '2024-12;0,52'
)

# 5. "PDFs" falsos de atas do Copom (sao arquivos de texto com nome .pdf)
foreach ($n in 273, 274, 275) {
    New-ArquivoTreino "ata-copom-$n.pdf" @(
        "Arquivo de treino: ata da reunião $n do Copom.",
        'Isto NÃO é um PDF de verdade. Se você abrir no leitor de PDF, ele vai reclamar.',
        'Use este arquivo só para praticar copiar, mover e renomear.'
    )
}
New-ArquivoTreino 'comunicado-copom-275.txt' @(
    'Arquivo de treino (resumo escrito para o curso, não é o texto oficial).',
    'Reunião 275 do Copom, 10/12/2025.',
    'Decisão: manter a meta da taxa Selic em 15,00% ao ano.',
    'Próximo passo para estudar: ler a ata completa no site do Banco Central.'
)

# 6. Notas de aula das disciplinas do Insper
New-ArquivoTreino 'notas-macro-aula01.txt' @(
    'Macroeconomia II - Aula 01',
    'Tema: regra de Taylor e a função de reação do Banco Central.',
    'i = r* + pi + 0,5 (pi - pi*) + 0,5 (hiato do produto)',
    'Exemplo: r* = 5%, pi = 4%, meta = 3%, hiato = 0  ->  i = 5 + 4 + 0,5 = 9,5%',
    'TODO: comparar com a Selic de 15,00% decidida pelo Copom.'
)
New-ArquivoTreino 'notas-macro-aula02.txt' @(
    'Macroeconomia II - Aula 02',
    'Tema: expectativas de inflação e o boletim Focus.',
    'O Copom olha a inflação esperada para o horizonte relevante, não só a de hoje.',
    'TODO: baixar a série do IPCA no site do IBGE.'
)
New-ArquivoTreino 'notas-econometria-aula03.txt' @(
    'Econometria - Aula 03',
    'Tema: MQO com mais de um regressor.',
    'beta_chapeu = (X''X)^(-1) X''y',
    'Exercício: regredir a Selic na inflação defasada (dados no csv da Selic).'
)
New-ArquivoTreino 'notas de aula micro.txt' @(
    'Microeconomia - notas soltas',
    'Este arquivo tem espaços no nome de propósito: use aspas ou a tecla Tab.'
)

# 7. Arquivos "do Word" falsos (texto com extensão .docx)
New-ArquivoTreino 'trabalho-econometria-v1.docx' @('Arquivo de treino (não abre no Word). Versão 1.')
New-ArquivoTreino 'trabalho-econometria-v2-FINAL.docx' @('Arquivo de treino (não abre no Word). Versão 2, a "final".')

# 8. Lixo temporário para apagar com curinga
New-ArquivoTreino 'rascunho1.tmp' @('lixo temporário 1')
New-ArquivoTreino 'rascunho2.tmp' @('lixo temporário 2')
New-ArquivoTreino 'rascunho3.tmp' @('lixo temporário 3')

# 9. Pasta antiga com arquivos (para praticar Remove-Item -Recurse)
New-ArquivoTreino 'downloads-antigos\selic-2019-rascunho.csv' @('reuniao;data;meta_selic', '221;06/02/2019;6,50')
New-ArquivoTreino 'downloads-antigos\leia-depois.txt' @('Arquivo antigo de treino. Pode apagar.')

# 10. Um log grande: 1.200 linhas, uma linha de ERRO a cada 100
$log = New-Object System.Collections.Generic.List[string]
for ($i = 1; $i -le 1200; $i++) {
    $minuto = [int][math]::Floor(($i - 1) / 60)
    $segundo = ($i - 1) % 60
    $hora = '{0:00}:{1:00}:{2:00}' -f (9 + [int][math]::Floor($minuto / 60)), ($minuto % 60), $segundo
    if ($i % 100 -eq 0) {
        $log.Add("2025-12-10 $hora ERRO  linha $i  falha ao baixar a série 432 do SGS (tempo esgotado)")
    } else {
        $log.Add("2025-12-10 $hora INFO  linha $i  série 432 do SGS baixada com sucesso")
    }
}
New-ArquivoTreino 'log-download-bcb.txt' $log.ToArray()

# 11. Um arquivo oculto (para ver com ls -Force)
New-ArquivoTreino '.anotacoes-ocultas.txt' @('Você achou o arquivo oculto. Ele só aparece com ls -Force.')
Set-Oculto '.anotacoes-ocultas.txt'

# 12. Leia-me
New-ArquivoTreino 'LEIA-ME.txt' @(
    'Pasta de treino do Módulo 1 (Terminal) do curso-ia.',
    'Tudo aqui é de mentira ou de exemplo. Pode bagunçar e apagar à vontade.',
    'Fontes dos números: meta Selic (BCB, série 432 do SGS) e IPCA 2024 (IBGE).',
    'Para recomeçar: rode criar-bagunca.ps1 de novo com -Recriar.'
)

# 13. Resumo
$total = (Get-ChildItem -LiteralPath $base -Recurse -File -Force | Measure-Object).Count
Write-Host ''
Write-Host "Pronto! Pasta de treino criada em: $base"
Write-Host "Arquivos criados: $total (2 deles ocultos)"
Write-Host 'Proximo passo: cd ~\treino-terminal   e depois   ls'
