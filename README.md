# py downloader

Script Python para download automático de vídeos do YouTube em lote com qualidade 720p.

## 📋 Requisitos

- Python 3.6+
- yt-dlp
- FFmpeg (necessário para combinar vídeo e áudio em alta qualidade)

## ⚙️ Instalação

### 1. Instalar FFmpeg

O FFmpeg é **obrigatório** para downloads em 720p/480p.

**Ubuntu/Debian:**

```bash
sudo apt-get update
sudo apt-get install ffmpeg
```

**Fedora:**

```bash
sudo dnf install ffmpeg
```

**macOS:**

```bash
brew install ffmpeg
```

**Windows:**

```bash
choco install ffmpeg
```

Verifique a instalação:

```bash
ffmpeg -version
```

### 2. Criar ambiente virtual (recomendado)

**Linux/Mac:**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar dependências Python

```bash
pip install -r requirements.txt
```

Ou manualmente:

```bash
pip install yt-dlp
```

## 🚀 Como usar

### 1. Prepare o arquivo playlist.txt

Crie ou edite o arquivo `playlist.txt` na raiz do projeto e adicione as URLs dos vídeos, uma por linha:

```
https://www.youtube.com/watch?v=exemplo1
https://www.youtube.com/watch?v=exemplo2
https://www.youtube.com/watch?v=exemplo3
```

### 2. Execute o script

Com o ambiente virtual ativado:

```bash
python youtube_downloader.py
```

O script irá:

- ✅ Verificar se o FFmpeg está instalado
- ✅ Ler todas as URLs do `playlist.txt`
- ✅ Baixar cada vídeo em 720p (ou 480p se indisponível)
- ✅ Renomear automaticamente para o padrão `01-NOME.mp4`
- ✅ Registrar erros em `erros.txt`

## 📁 Estrutura do projeto

```
.
├── youtube_downloader.py   # Script principal
├── playlist.txt             # Arquivo com URLs dos vídeos (uma por linha)
├── requirements.txt         # Dependências Python
├── venv/                    # Ambiente virtual (criado após instalação)
├── downloads/               # Vídeos baixados (criada automaticamente)
└── erros.txt               # Log de erros (criado se houver falhas)
```

## ⚙️ Configurações padrão

- **Qualidade**: 720p (fallback automático para 480p se indisponível)
- **Formato dos arquivos**: `01-NOME DO VIDEO.mp4`, `02-NOME DO VIDEO.mp4`, etc.
- **Nomes**: Sempre em UPPERCASE
- **Pasta de destino**: `downloads/` (criada automaticamente)
- **Log de erros**: `erros.txt` com formato `DD/MM/AAAA HH:MM - NOME - ERRO`

## ✅ Exemplo de saída

Após a execução, você terá:

```
downloads/
├── 01-DETONAUTAS - DIA COMUM.mp4
├── 02-DETONAUTAS - ATÉ QUANDO ESPERAR.mp4
└── 03-CHARLIE BROWN JR - CÉU AZUL.mp4
```

E se houver erros:

```
erros.txt:
07/02/2026 16:37 - VIDEO INDISPONIVEL - Video unavailable
07/02/2026 16:40 - VIDEO PRIVADO - This video is private
```

## 🔧 Resolução de problemas

### Erro: "ffmpeg is not installed"

Você precisa instalar o FFmpeg (veja seção de Instalação acima).

### Erro ao ativar ambiente virtual no Windows PowerShell

Execute como administrador:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Downloads em baixa qualidade

Certifique-se de que o FFmpeg está instalado corretamente:

```bash
ffmpeg -version
```

## 📝 Notas

- O script numera os vídeos sequencialmente (01, 02, 03...)
- Se um vídeo falhar, o download continua para os próximos
- Todos os erros são registrados em `erros.txt` para análise posterior
- Sempre ative o ambiente virtual antes de executar o script
- Use `deactivate` para sair do ambiente virtual
