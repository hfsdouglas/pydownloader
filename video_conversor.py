#!/usr/bin/env python3
"""
Script para converter vídeos para o formato MP4 mais compatível
Converte todos os vídeos da pasta downloads/ usando FFmpeg
"""

import os
import shutil
import subprocess
from pathlib import Path
from datetime import datetime


def verificar_ffmpeg():
    """Verifica se o ffmpeg está instalado"""
    if shutil.which("ffmpeg") is None:
        print("\n" + "=" * 60)
        print("❌ ERRO: FFmpeg não está instalado!")
        print("=" * 60)
        print("\nO FFmpeg é necessário para converter os vídeos.")
        print("\nPara instalar:")
        print("  Ubuntu/Debian: sudo apt-get install ffmpeg")
        print("  Fedora: sudo dnf install ffmpeg")
        print("  Arch: sudo pacman -S ffmpeg")
        print("  macOS: brew install ffmpeg")
        print("  Windows: choco install ffmpeg")
        print("\n" + "=" * 60)
        return False
    return True


def log_erro(mensagem):
    """
    Registra erros no arquivo erros_conversao.txt
    
    Args:
        mensagem (str): Mensagem de erro a ser registrada
    """
    timestamp = datetime.now().strftime("%d/%m/%Y %H:%M")
    with open("erros_conversao.txt", "a", encoding="utf-8") as f:
        f.write(f"{timestamp} - {mensagem}\n")


def converter_video(arquivo_entrada, pasta_saida):
    """
    Converte um vídeo para MP4 compatível
    
    Args:
        arquivo_entrada (Path): Caminho do arquivo de entrada
        pasta_saida (Path): Pasta onde salvar o arquivo convertido
    
    Returns:
        bool: True se sucesso, False se erro
    """
    
    # Nome do arquivo de saída
    nome_base = arquivo_entrada.stem
    arquivo_saida = pasta_saida / f"{nome_base}.mp4"
    
    # Se já existir um arquivo convertido, pular
    if arquivo_saida.exists():
        print(f"⏭️  Pulando (já existe): {arquivo_saida.name}")
        return True
    
    print(f"\n🔄 Convertendo: {arquivo_entrada.name}")
    
    # Comando FFmpeg para conversão
    # -c:v libx264: codec de vídeo H.264 (universal)
    # -preset medium: balanço entre velocidade e qualidade
    # -crf 23: qualidade (18-28, 23 é padrão)
    # -c:a aac: codec de áudio AAC (universal)
    # -b:a 192k: bitrate de áudio
    # -movflags +faststart: otimiza para streaming
    comando = [
        'ffmpeg',
        '-i', str(arquivo_entrada),      # Arquivo de entrada
        '-c:v', 'libx264',                # Codec de vídeo H.264
        '-preset', 'medium',              # Velocidade de codificação
        '-crf', '23',                     # Qualidade
        '-c:a', 'aac',                    # Codec de áudio AAC
        '-b:a', '192k',                   # Bitrate de áudio
        '-movflags', '+faststart',        # Otimização para streaming
        '-y',                             # Sobrescrever sem perguntar
        str(arquivo_saida)                # Arquivo de saída
    ]
    
    try:
        # Executar conversão
        resultado = subprocess.run(
            comando,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=True
        )
        
        print(f"✅ Convertido: {arquivo_saida.name}")
        return True
        
    except subprocess.CalledProcessError as e:
        erro_msg = f"{arquivo_entrada.name} - Erro na conversão: {e.stderr[:200]}"
        print(f"❌ Erro: {arquivo_entrada.name}")
        log_erro(erro_msg)
        return False
    except Exception as e:
        erro_msg = f"{arquivo_entrada.name} - {str(e)}"
        print(f"❌ Erro: {arquivo_entrada.name}")
        log_erro(erro_msg)
        return False


def main():
    """Função principal"""
    
    print("=" * 60)
    print("        🎬 CONVERSOR DE VÍDEOS PARA MP4")
    print("=" * 60)
    
    # Verificar FFmpeg
    if not verificar_ffmpeg():
        return
    
    # Pasta de origem
    pasta_downloads = Path("downloads")
    
    # Verificar se a pasta downloads existe
    if not pasta_downloads.exists():
        print("\n❌ Pasta 'downloads' não encontrada!")
        print("📁 Certifique-se de que a pasta 'downloads' existe.")
        return
    
    # Criar pasta para vídeos convertidos
    pasta_convertidos = Path("downloads_convertidos")
    pasta_convertidos.mkdir(parents=True, exist_ok=True)
    
    # Extensões de vídeo suportadas
    extensoes_video = [
        '.mp4', '.avi', '.mkv', '.mov', '.flv', 
        '.wmv', '.webm', '.m4v', '.mpg', '.mpeg'
    ]
    
    # Listar todos os vídeos na pasta downloads
    videos = []
    for ext in extensoes_video:
        videos.extend(pasta_downloads.glob(f"*{ext}"))
    
    if not videos:
        print("\n❌ Nenhum vídeo encontrado na pasta 'downloads'")
        return
    
    print(f"\n📋 Encontrados {len(videos)} vídeo(s) para converter")
    print(f"📁 Pasta de origem: {pasta_downloads}/")
    print(f"📁 Pasta de destino: {pasta_convertidos}/")
    print(f"🎬 Formato de saída: MP4 (H.264 + AAC)")
    print(f"📄 Log de erros: erros_conversao.txt")
    print("\n" + "=" * 60)
    
    # Converter cada vídeo
    sucesso = 0
    falhas = 0
    
    for video in videos:
        if converter_video(video, pasta_convertidos):
            sucesso += 1
        else:
            falhas += 1
    
    # Resumo
    print("\n" + "=" * 60)
    print(f"✅ Conversões concluídas: {sucesso}")
    print(f"❌ Falhas: {falhas}")
    
    if sucesso > 0:
        print(f"\n📁 Vídeos convertidos salvos em: {pasta_convertidos}/")
        print("\n💡 Dica: Você pode deletar os arquivos originais se")
        print("   as conversões estiverem corretas.")
    
    print("=" * 60)


if __name__ == "__main__":
    main()