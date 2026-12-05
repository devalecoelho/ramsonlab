"""
crypto_demo.py
----------------
Demonstração educacional de criptografia simétrica aplicada a arquivos.

O QUE ESTE SCRIPT FAZ:
  - Gera arquivos de teste de exemplo em ./test_files/
  - Criptografa esses arquivos com AES (via Fernet, da lib `cryptography`)
  - Descriptografa os arquivos de volta ao conteúdo original
  - Mostra, passo a passo, como chaves simétricas funcionam

O QUE ESTE SCRIPT **NÃO** FAZ (por design, propositalmente):
  - Não criptografa arquivos fora da pasta de teste
  - Não gera nenhuma mensagem de "resgate"
  - Não se espalha, não persiste, não roda em segundo plano
  - Não apaga a chave nem o conteúdo original (a chave é sempre salva
    localmente em key.key, de forma visível, para fins didáticos)

Objetivo: entender a mecânica criptográfica que softwares maliciosos
abusam, sem produzir uma ferramenta capaz de causar dano real.

Uso:
    python crypto_demo.py gerar-testes
    python crypto_demo.py criptografar
    python crypto_demo.py descriptografar
"""

import os
import sys
from pathlib import Path

try:
    from cryptography.fernet import Fernet
except ImportError:
    print("Dependência ausente. Instale com: pip install cryptography")
    sys.exit(1)

BASE_DIR = Path(__file__).parent
TEST_DIR = BASE_DIR / "test_files"
KEY_PATH = BASE_DIR / "key.key"
ENCRYPTED_SUFFIX = ".enc"


def gerar_arquivos_teste():
    """Cria alguns arquivos .txt de exemplo para a demonstração."""
    TEST_DIR.mkdir(exist_ok=True)
    exemplos = {
        "documento1.txt": "Este é um arquivo de teste número 1.\nConteúdo totalmente fictício.\n",
        "documento2.txt": "Relatório de exemplo - dados fictícios para o laboratório.\n",
        "notas.txt": "Lista de compras fictícia:\n- Item A\n- Item B\n- Item C\n",
    }
    for nome, conteudo in exemplos.items():
        caminho = TEST_DIR / nome
        caminho.write_text(conteudo, encoding="utf-8")
        print(f"[+] Criado: {caminho}")
    print(f"\n{len(exemplos)} arquivo(s) de teste criado(s) em {TEST_DIR}")


def gerar_ou_carregar_chave() -> bytes:
    if KEY_PATH.exists():
        print(f"[i] Reutilizando chave existente em {KEY_PATH}")
        return KEY_PATH.read_bytes()
    chave = Fernet.generate_key()
    KEY_PATH.write_bytes(chave)
    print(f"[+] Nova chave gerada e salva em {KEY_PATH}")
    print("    (Em um cenário real, essa chave NUNCA deveria ficar junto")
    print("     dos arquivos criptografados — isso é só para fins didáticos.)")
    return chave


def criptografar():
    if not TEST_DIR.exists() or not any(TEST_DIR.glob("*.txt")):
        print("[!] Nenhum arquivo de teste encontrado. Rode: python crypto_demo.py gerar-testes")
        return

    chave = gerar_ou_carregar_chave()
    f = Fernet(chave)

    arquivos = list(TEST_DIR.glob("*.txt"))
    for caminho in arquivos:
        dados = caminho.read_bytes()
        dados_criptografados = f.encrypt(dados)
        destino = caminho.with_suffix(caminho.suffix + ENCRYPTED_SUFFIX)
        destino.write_bytes(dados_criptografados)
        caminho.unlink()  # remove o original — só o .enc permanece
        print(f"[+] Criptografado: {caminho.name} -> {destino.name}")

    print(f"\n{len(arquivos)} arquivo(s) criptografado(s).")
    print("Para reverter, rode: python crypto_demo.py descriptografar")


def descriptografar():
    if not KEY_PATH.exists():
        print("[!] Chave não encontrada. Não é possível descriptografar sem ela.")
        return

    chave = KEY_PATH.read_bytes()
    f = Fernet(chave)

    arquivos = list(TEST_DIR.glob(f"*{ENCRYPTED_SUFFIX}"))
    if not arquivos:
        print("[!] Nenhum arquivo criptografado encontrado.")
        return

    for caminho in arquivos:
        dados_criptografados = caminho.read_bytes()
        try:
            dados = f.decrypt(dados_criptografados)
        except Exception as e:
            print(f"[!] Falha ao descriptografar {caminho.name}: {e}")
            continue
        destino = caminho.with_suffix("")  # remove o sufixo .enc
        destino.write_bytes(dados)
        caminho.unlink()
        print(f"[+] Restaurado: {caminho.name} -> {destino.name}")

    print(f"\nArquivo(s) restaurado(s) com sucesso.")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return

    comando = sys.argv[1]
    comandos = {
        "gerar-testes": gerar_arquivos_teste,
        "criptografar": criptografar,
        "descriptografar": descriptografar,
    }

    acao = comandos.get(comando)
    if acao is None:
        print(f"Comando desconhecido: {comando}")
        print(f"Comandos disponíveis: {', '.join(comandos.keys())}")
        return

    acao()


if __name__ == "__main__":
    main()
