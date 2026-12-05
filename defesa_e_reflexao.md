# Reflexão sobre Defesa contra Malwares

Este documento complementa o laboratório prático e discute, em nível
conceitual, como ransomware e keyloggers reais operam, e quais camadas de
defesa mitigam cada etapa do ataque.

## 1. Ransomware

### 1.1 Como funciona na prática (visão geral, sem receita de implementação)
1. **Entrega**: phishing, anexos maliciosos, exploração de vulnerabilidades,
   RDP exposto com credenciais fracas, ou supply chain.
2. **Execução e persistência**: o malware se estabelece no sistema e garante
   que volte a rodar após reinicializações.
3. **Descoberta**: mapeia discos locais, unidades de rede e backups
   acessíveis.
4. **Criptografia em massa**: cifra arquivos do usuário com uma chave gerada
   no momento do ataque, frequentemente usando um esquema híbrido
   (AES para os arquivos + RSA para proteger a chave AES).
5. **Nota de resgate**: deixa instruções de pagamento, normalmente exigindo
   criptomoeda, com prazo e ameaças de aumento do valor ou vazamento de
   dados (dupla extorsão).

### 1.2 Camadas de defesa
| Camada | Medida | Observação |
|---|---|---|
| Prevenção | Atualizações e patches em dia | Fecha as vulnerabilidades mais exploradas |
| Prevenção | Autenticação multifator (MFA) | Reduz drasticamente o uso de credenciais roubadas |
| Prevenção | Filtro de e-mail / anti-phishing | Bloqueia o vetor de entrada mais comum |
| Detecção | Antivírus / EDR com análise comportamental | Detecta padrões de criptografia em massa, não só assinaturas |
| Contenção | Segmentação de rede | Limita o alcance lateral do malware |
| Contenção | Privilégio mínimo (least privilege) | Reduz o que uma conta comprometida pode criptografar |
| Recuperação | Backups 3-2-1 offline/imutáveis | É a defesa mais eficaz contra o impacto final: 3 cópias, 2 mídias diferentes, 1 fora do ambiente e desconectada |
| Organizacional | Plano de resposta a incidentes testado | Reduz o tempo de reação e o dano |
| Humana | Treinamento de conscientização | Usuários reconhecem phishing e não executam anexos suspeitos |

### 1.3 Por que backups "normais" não bastam
Backups conectados continuamente à rede também podem ser criptografados.
A defesa real depende de backups **imutáveis** ou **air-gapped** (fisicamente
ou logicamente desconectados na maior parte do tempo).

## 2. Keyloggers

### 2.1 Como funcionam na prática
- **Baseados em hook de teclado** (API do SO ou bibliotecas como pynput):
  interceptam eventos de tecla no nível do sistema operacional.
- **Baseados em hardware**: dispositivo físico entre teclado e computador.
- **Furtividade**: processos maliciosos tentam se disfarçar com nomes de
  processos legítimos, rodar sem janela visível, se injetar em outros
  processos, e usar técnicas anti-debugging/anti-VM.
- **Exfiltração**: envio periódico dos dados capturados por e-mail, FTP,
  webhook ou canal de C2 (comando e controle), geralmente com algum tipo
  de ofuscação ou criptografia para evitar detecção de rede.

### 2.2 Camadas de defesa
| Camada | Medida | Observação |
|---|---|---|
| Prevenção | Evitar instalar software de fontes não confiáveis | Vetor de entrada mais comum para keyloggers |
| Detecção | Antivírus com heurística/comportamento | Detecta hooks de teclado suspeitos e processos anômalos |
| Detecção | Monitoramento de processos e de rede (EDR/XDR) | Identifica exfiltração incomum de dados |
| Mitigação | Autenticação multifator | Mesmo com senha capturada, o atacante não acessa a conta |
| Mitigação | Gerenciador de senhas com autopreenchimento | Reduz a digitação manual de credenciais sensíveis |
| Organizacional | Controle de aplicativos (allowlisting) | Impede execução de binários não autorizados |
| Humana | Conscientização sobre engenharia social | Reduz a instalação voluntária do malware via phishing |

## 3. Boas práticas gerais (defesa em profundidade)

1. **Antivírus/EDR atualizado** em todos os endpoints.
2. **Firewall** bem configurado, bloqueando tráfego de saída não esperado
   (muitos malwares são detectados justamente pela comunicação de rede
   incomum que geram).
3. **Sandboxing**: executar arquivos e anexos suspeitos em ambiente isolado
   antes de permitir acesso ao sistema real — é exatamente o que este
   laboratório simula ao rodar tudo em pastas de teste isoladas.
4. **Conscientização do usuário**: a maioria dos incidentes graves começa
   com uma ação humana (clique em link, execução de anexo). Treinamento
   recorrente é uma das defesas mais custo-efetivas que existem.
5. **Princípio do menor privilégio**: contas de usuário não devem ter
   permissões administrativas desnecessárias.
6. **Backups testados e isolados**: a defesa de "último recurso" contra
   ransomware.
7. **Atualizações de segurança em dia**: a maioria dos exploits usados em
   ataques automatizados abusa de vulnerabilidades já corrigidas, mas não
   aplicadas.

## 4. Conclusão

A simulação prática (scripts de criptografia reversível e captura de
teclas visível) demonstra a mecânica técnica por trás desses dois tipos de
malware sem reproduzir os elementos que os tornam armas reais: extorsão,
furtividade e exfiltração não autorizada. A defesa eficaz combina camadas
técnicas (antivírus, firewall, sandboxing, backups) com camadas
organizacionais e humanas (treinamento, políticas de privilégio mínimo,
planos de resposta a incidentes).
