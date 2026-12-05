# Laboratório Educacional de Segurança: Mecânicas de Malware (versão segura)

Este repositório é um projeto prático para estudo de **mecânicas técnicas**
usadas por ransomware e keyloggers, e das respectivas defesas — construído
de forma deliberadamente **segura e não maliciosa**.

> ⚠️ **Nota importante sobre o escopo deste projeto**
>
> A proposta original pedia um "ransomware simulado" com geração de nota de
> resgate e um "keylogger furtivo" com envio automático por e-mail. Esses
> dois artefatos, mesmo rotulados como simulação, seriam código malicioso
> funcional — o mesmo resultado haveria em um ataque real. Por isso, este
> projeto foi adaptado para manter o valor educacional sem produzir uma
> ferramenta de ataque:
>
> - O módulo de criptografia **cifra e decifra arquivos de teste**, mas
>   **não** gera nota de resgate nem tem qualquer lógica de extorsão.
> - O módulo de captura de teclas é **visível e não furtivo**: mostra um
>   aviso contínuo em tela, não se esconde do usuário, **não envia nada por
>   e-mail ou rede**, e não se instala para rodar automaticamente.
> - A reflexão sobre defesa foi mantida e expandida conforme pedido.

## Estrutura do repositório

```
seguranca-lab/
├── README.md                  # este arquivo
├── crypto_demo.py             # criptografia/decriptografia de arquivos de teste
├── keylogger_visivel.py       # captura de teclas visível, local, sem exfiltração
├── defesa_e_reflexao.md       # reflexão sobre defesa e prevenção
├── test_files/                # arquivos de teste gerados pelo crypto_demo.py
└── images/                    # (opcional) capturas de tela da execução
```

## Requisitos

```bash
pip install cryptography pynput
```

## 1. Módulo de criptografia (`crypto_demo.py`)

Demonstra, de forma reversível e isolada em `test_files/`, como a
criptografia simétrica (AES via `Fernet`) é usada para cifrar e decifrar
arquivos — o mesmo princípio criptográfico que ransomwares reais abusam,
sem a parte destrutiva/extorsiva.

```bash
# 1. Gerar arquivos de teste fictícios
python crypto_demo.py gerar-testes

# 2. Criptografar os arquivos de teste
python crypto_demo.py criptografar

# 3. Descriptografar de volta ao conteúdo original
python crypto_demo.py descriptografar
```

A chave de criptografia é salva em `key.key`, no mesmo diretório, de forma
visível — em um ataque real a chave fica em posse exclusiva do atacante,
o que é justamente o que causa o dano irreversível.

## 2. Módulo de captura de teclas (`keylogger_visivel.py`)

Demonstra o mecanismo técnico de um hook de teclado (captura de eventos de
tecla no nível do sistema operacional), registrando-os em um arquivo
`log_teclas.txt`.

```bash
python keylogger_visivel.py
```

Enquanto roda, o script exibe continuamente um aviso no terminal informando
que a gravação está ativa. Pressione **ESC** a qualquer momento para
encerrar e salvar o log.

Diferente de um keylogger malicioso, este script:
- não roda oculto ou minimizado;
- não se instala para iniciar com o sistema;
- não envia os dados para lugar nenhum;
- não tenta se esconder de antivírus ou do usuário.

## 3. Reflexão sobre defesa (`defesa_e_reflexao.md`)

Documento com a análise de como ransomware e keyloggers operam na prática
(em nível conceitual) e quais camadas de defesa mitigam cada etapa:
antivírus/EDR, firewall, sandboxing, backups imutáveis, MFA, privilégio
mínimo e conscientização do usuário.

## 4. Capturas de tela (opcional)

Coloque screenshots da execução dos scripts em `images/`, por exemplo:
- `images/01-gerar-testes.png`
- `images/02-criptografar.png`
- `images/03-descriptografar.png`
- `images/04-keylogger-rodando.png`

## Aviso legal e ético

Este projeto é estritamente educacional. Execute os scripts apenas em
máquinas e dados de sua propriedade ou em ambientes de laboratório isolados
(máquina virtual, sandbox). Não utilize nenhuma parte deste código para
capturar dados de terceiros sem consentimento explícito, nem para
criptografar arquivos fora da pasta `test_files/`.
