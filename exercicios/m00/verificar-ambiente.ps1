# verificar-ambiente.ps1
# Curso de IA, modulo 0, capitulo 0.6
#
# Verifica se as ferramentas do curso estao instaladas e imprime
# OK ou FALTANDO para cada uma. O script so le informacoes:
# nao instala, nao apaga e nao muda nada no computador.
#
# Como rodar (sem mudar a politica de execucao do Windows):
#   powershell -ExecutionPolicy Bypass -File .\verificar-ambiente.ps1
#
# Funciona no Windows PowerShell 5.1 e no PowerShell 7.
# O texto nao tem acentos de proposito: o PowerShell 5.1 le arquivos
# sem BOM com outra codificacao e mostraria letras estranhas.

$ferramentas = @(
    @{ Nome = 'Git';         Comando = 'git';    Argumento = '--version' },
    @{ Nome = 'Node.js';     Comando = 'node';   Argumento = '-v' },
    @{ Nome = 'npm';         Comando = 'npm';    Argumento = '-v' },
    @{ Nome = 'Python';      Comando = 'python'; Argumento = '--version' },
    @{ Nome = 'Lancador py'; Comando = 'py';     Argumento = '--version' },
    @{ Nome = 'VS Code';     Comando = 'code';   Argumento = '--version' },
    @{ Nome = 'Claude Code'; Comando = 'claude'; Argumento = '--version' }
)

$totalOk = 0
$faltando = @()

Write-Host ''
Write-Host 'Verificacao do ambiente do curso-ia'
Write-Host ('PowerShell ' + $PSVersionTable.PSVersion.ToString())
Write-Host ''

foreach ($item in $ferramentas) {
    $status = 'FALTANDO'
    $detalhe = ''
    $caminho = ''

    # 1. Procura o programa no PATH. Fica so com programas de verdade
    #    (Application), o que pula atalhos .ps1 como o npm.ps1.
    $achados = @(Get-Command -Name $item.Comando -CommandType Application -ErrorAction SilentlyContinue)

    if ($achados.Count -eq 0) {
        $detalhe = "comando '" + $item.Comando + "' nao encontrado no PATH"
    }
    else {
        $caminho = $achados[0].Source

        if ($caminho -like '*\WindowsApps\python*.exe') {
            # Atalho da Microsoft Store: parece Python, mas so abre a loja.
            $detalhe = 'o primeiro python do PATH e o atalho da Microsoft Store (nao e o Python de verdade)'
            if ($achados.Count -gt 1) {
                $detalhe = $detalhe + '; outro python existe mais abaixo no PATH'
            }
        }
        else {
            # 2. Roda o programa pedindo a versao. O try/catch impede que
            #    um erro aqui interrompa o resto da verificacao.
            try {
                $saida = & $caminho $item.Argumento 2>&1
                $codigo = $LASTEXITCODE
                $primeiraLinha = ''
                foreach ($linha in $saida) {
                    $texto = "$linha".Trim()
                    if ($texto -ne '') { $primeiraLinha = $texto; break }
                }
                if ($codigo -eq 0 -and $primeiraLinha -ne '') {
                    $status = 'OK'
                    $detalhe = $primeiraLinha
                }
                else {
                    $detalhe = 'o comando existe, mas falhou (codigo ' + $codigo + '): ' + $primeiraLinha
                }
            }
            catch {
                $detalhe = 'erro ao executar: ' + $_.Exception.Message
            }
        }
    }

    if ($status -eq 'OK') {
        $totalOk = $totalOk + 1
        $cor = 'Green'
    }
    else {
        $faltando += $item.Nome
        $cor = 'Red'
    }

    $linhaStatus = '{0,-10} {1,-12} {2}' -f ('[' + $status + ']'), $item.Nome, $detalhe
    Write-Host $linhaStatus -ForegroundColor $cor
    if ($caminho -ne '') {
        Write-Host ('{0,-10} {1,-12} {2}' -f '', '', $caminho) -ForegroundColor DarkGray
    }
}

Write-Host ''
Write-Host ('Resumo: ' + $totalOk + ' de ' + $ferramentas.Count + ' ferramentas OK.')
if ($faltando.Count -gt 0) {
    Write-Host ('Faltando: ' + ($faltando -join ', ')) -ForegroundColor Yellow
    Write-Host 'Veja a tabela "Se falhar, faca isso" no capitulo 0.6.'
    exit 1
}
Write-Host 'Tudo pronto para o modulo 1.' -ForegroundColor Green
exit 0
