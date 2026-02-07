#!/usr/bin/env python3
"""
Script para download de vídeos do YouTube
Lê URLs de um arquivo playlist.txt e baixa em 720p (ou 480p se indisponível)
"""

import sys
import os
import shutil
from pathlib import Path
from datetime import datetime

try:
    import yt_dlp
except ImportError:
    print("Instalando yt-dlp...")
    os.system(f"{sys.executable} -m pip install yt-dlp")
    import yt_dlp


def verificar_ffmpeg():
    """Verifica se o ffmpeg está instalado"""
    if shutil.which("ffmpeg") is None:
        print("\n" + "=" * 60)
        print("⚠️  AVISO: FFmpeg não está instalado!")
        print("=" * 60)
        print("\nO FFmpeg é necessário para combinar vídeo e áudio.")
        print("\nPara instalar:")
        print("  Ubuntu/Debian: sudo apt-get install ffmpeg")
        print("  Fedora: sudo dnf install ffmpeg")
        print("  Arch: sudo pacman -S ffmpeg")
        print("  macOS: brew install ffmpeg")
        print("  Windows: baixe em https://ffmpeg.org/download.html")
        print("\n" + "=" * 60)
        
        resposta = input("\nContinuar mesmo assim? (s/n): ").strip().lower()
        if resposta != 's':
            print("\n❌ Download cancelado.")
            sys.exit(1)
        return False
    return True


def log_erro(mensagem):
    """
    Registra erros no arquivo erros.txt
    
    Args:
        mensagem (str): Mensagem de erro a ser registrada
    """
    timestamp = datetime.now().strftime("%d/%m/%Y %H:%M")
    with open("erros.txt", "a", encoding="utf-8") as f:
        f.write(f"{timestamp} - {mensagem}\n")


def download_video(url, index):
    """
    Faz download de um vídeo do YouTube
    
    Args:
        url (str): URL do vídeo do YouTube
        index (int): Número sequencial do vídeo
    
    Returns:
        bool: True se sucesso, False se erro
    """
    
    # Criar pasta downloads se não existir
    Path("downloads").mkdir(parents=True, exist_ok=True)
    
    # Configurações do yt-dlp
    # Força MP4 com codec H.264 (máxima compatibilidade) e AAC para áudio
    # Prioriza 720p, se não disponível usa 480p
    ydl_opts = {
        'format': 'bestvideo[ext=mp4][height<=720]+bestaudio[ext=m4a]/bestvideo[ext=mp4][height<=480]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': 'downloads/temp_%(title)s.%(ext)s',
        'merge_output_format': 'mp4',  # Força merge em MP4
        'postprocessors': [{
            'key': 'FFmpegVideoConvertor',
            'preferedformat': 'mp4',  # Garante conversão para MP4
        }],
        'postprocessor_args': [
            '-c:v', 'libx264',      # Codec de vídeo H.264 (universal)
            '-preset', 'medium',     # Balanço entre velocidade e qualidade
            '-crf', '23',            # Qualidade (18-28, 23 é padrão)
            '-c:a', 'aac',           # Codec de áudio AAC (universal)
            '-b:a', '192k',          # Bitrate de áudio
            '-movflags', '+faststart' # Otimiza para streaming/reprodução
        ],
        'quiet': False,
        'no_warnings': False,
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"\n📥 [{index:02d}] Baixando: {url}")
            
            # Extrair informações do vídeo
            info = ydl.extract_info(url, download=False)
            titulo_original = info.get('title', 'SEM_TITULO')
            
            # Baixar o vídeo
            ydl.download([url])
            
            # Renomear arquivo para o padrão solicitado
            titulo_uppercase = titulo_original.upper()
            nome_final = f"{index:02d}-{titulo_uppercase}"
            
            # Encontrar o arquivo baixado (pode ter .mp4 ou outro)
            for arquivo in Path("downloads").glob(f"temp_{titulo_original}.*"):
                extensao = arquivo.suffix
                # Se não for .mp4, força a extensão
                if extensao.lower() != '.mp4':
                    extensao = '.mp4'
                
                novo_nome = Path("downloads") / f"{nome_final}{extensao}"
                arquivo.rename(novo_nome)
                print(f"✅ Salvo como: {nome_final}{extensao}")
                break
            
            return True
            
    except Exception as e:
        erro_msg = f"{titulo_original if 'titulo_original' in locals() else 'DESCONHECIDO'} - {str(e)}"
        print(f"❌ Erro: {erro_msg}")
        log_erro(erro_msg)
        return False


def main():
    """Função principal"""
    
    print("=" * 60)
    print("        📺 YOUTUBE DOWNLOADER")
    print("=" * 60)
    
    # Verificar FFmpeg
    verificar_ffmpeg()
    
    # Verificar se o arquivo playlist.txt existe
    if not Path("playlist.txt").exists():
        print("\n❌ Arquivo 'playlist.txt' não encontrado!")
        print("📝 Crie um arquivo 'playlist.txt' com uma URL por linha.")
        return
    
    # Ler URLs do arquivo
    with open("playlist.txt", "r", encoding="utf-8") as f:
        urls = [line.strip() for line in f if line.strip()]
    
    if not urls:
        print("\n❌ Nenhuma URL encontrada no arquivo playlist.txt")
        return
    
    print(f"\n📋 Encontradas {len(urls)} URL(s) para baixar")
    print(f"📁 Salvando em: downloads/")
    print(f"🎬 Qualidade: 720p (ou 480p se indisponível)")
    print(f"📄 Log de erros: erros.txt\n")
    print("=" * 60)
    
    # Baixar cada vídeo
    sucesso = 0
    falhas = 0
    
    for index, url in enumerate(urls, start=1):
        if download_video(url, index):
            sucesso += 1
        else:
            falhas += 1
    
    # Resumo
    print("\n" + "=" * 60)
    print(f"✅ Downloads concluídos: {sucesso}")
    print(f"❌ Falhas: {falhas}")
    print("=" * 60)


if __name__ == "__main__":
    main()