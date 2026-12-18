# Cria a pasta de treino do modulo 4 em ~\cursos\treino-claude.
# Escreve somente dentro dessa pasta. Se ela ja existir, avisa e nao mexe em nada.
param([switch]$Recriar)

$pasta = Join-Path $HOME 'cursos\treino-claude'
$marca = Join-Path $pasta '.criado-pelo-curso'

if (Test-Path $pasta) {
    if ($Recriar -and (Test-Path $marca)) {
        Remove-Item -Recurse -Force $pasta
    }
    else {
        Write-Host "A pasta $pasta ja existe. Nada foi alterado."
        Write-Host "Use -Recriar para apagar e criar de novo (so funciona em pasta criada por este script)."
        return
    }
}

New-Item -ItemType Directory -Path $pasta | Out-Null
Set-Location $pasta
'criado pelo curso-ia, modulo 4' | Set-Content -Path $marca -Encoding UTF8

# Copia o arquivo com bugs para o 4.11 (fica ao lado deste script). O arquivo de testes NAO e copiado.
$origem = Join-Path $PSScriptRoot 'rendimento.py'
if (Test-Path $origem) {
    Copy-Item $origem (Join-Path $pasta 'rendimento.py')
}

$readme = @'
# treino-claude

Pasta de treino do modulo 4 (Programar com IA). Pode apagar quando terminar.
'@
Set-Content -Path (Join-Path $pasta 'README.md') -Value $readme -Encoding UTF8
Set-Content -Path (Join-Path $pasta '.gitignore') -Value ".criado-pelo-curso`n.claude/settings.local.json" -Encoding UTF8

git init -b main | Out-Null
git add .
git commit -m "chore: pasta de treino do modulo 4" | Out-Null
Write-Host "Pasta criada em $pasta"
git log --oneline
