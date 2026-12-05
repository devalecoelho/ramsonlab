"""
keylogger_visivel.py
---------------------
Demonstração educacional de captura de teclas — EXPLICITAMENTE NÃO FURTIVA.

Objetivo: entender o mecanismo técnico que keyloggers maliciosos abusam
(hooks de teclado), sem reproduzir o comportamento que os torna perigosos.

Diferenças deliberadas em relação a um keylogger malicioso real:
  - Exibe um aviso CONTÍNUO e bem visível, no próprio terminal, enquanto
    está gravando (nenhuma tentativa de rodar oculto, minimizado ou sem
    ícone na barra de tarefas).
  - NÃO se instala para iniciar automaticamente com o sistema.
  - NÃO envia os dados para lugar nenhum (nada de e-mail, rede, nuvem).
  - NÃO tenta se esconder de gerenciadores de tarefas, antivírus ou do
    próprio usuário.
  - Encerra e salva o arquivo de forma limpa ao apertar ESC ou Ctrl+C.
  - O arquivo de log é salvo em texto simples, no mesmo diretório,
    visível para quem o executou.

Dependência:
    pip install pynput

Uso:
    python keylogger_visivel.py
    (pressione ESC a qualquer momento para parar e salvar)
"""

import sys
from datetime import datetime
from pathlib import Path

try:
    from pynput import keyboard
except ImportError:
    print("Dependência ausente. Instale com: pip install pynput")
    sys.exit(1)

LOG_PATH = Path(__file__).parent / "log_teclas.txt"

BANNER = """
==================================================================
 [GRAVANDO] Este script está registrando as teclas digitadas
 nesta sessão, de forma visível e apenas para fins didáticos.
 Arquivo de saída: {log}
 Pressione ESC para parar e salvar.
==================================================================
"""


def montar_logger():
    buffer = []

    def registrar(tecla):
        timestamp = datetime.now().strftime("%H:%M:%S")
        try:
            caractere = tecla.char
        except AttributeError:
            caractere = f"[{tecla.name}]"
        buffer.append(f"{timestamp} {caractere}")

        if tecla == keyboard.Key.esc:
            salvar_e_sair(buffer)
            return False  # encerra o listener

    return registrar


def salvar_e_sair(buffer):
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(f"\n--- Sessão encerrada em {datetime.now().isoformat()} ---\n")
        f.write("\n".join(buffer))
        f.write("\n")
    print(f"\n[+] Log salvo em: {LOG_PATH}")
    print("[+] Sessão de gravação encerrada pelo usuário (ESC).")


def main():
    print(BANNER.format(log=LOG_PATH))
    registrar = montar_logger()
    with keyboard.Listener(on_press=registrar) as listener:
        listener.join()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[+] Interrompido pelo usuário (Ctrl+C). Encerrando.")
