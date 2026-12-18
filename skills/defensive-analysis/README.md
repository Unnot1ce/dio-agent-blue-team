# Skill: Defensive Analysis (`defensive-analysis`)

Skill de especialização do **DIO Agent** para atuar como mentor e analista sênior de **Blue Team (SOC, Resposta a Incidentes e Engenharia de Detecção)**.

Enquanto o arquivo `SKILL.md` contém as instruções operacionais que o agente segue, este `README.md` explica como a skill funciona na prática.

---

## O que esta skill faz

Em vez de entregar listas genéricas de comandos ou diagnósticos apressados, o agente conduz a análise de forma estruturada e investigativa:

1. **Valida o contexto antes de agir (Modo A):** se o usuário descreve um cenário vago (ex.: *"meu servidor Ubuntu de laboratório está exposto na internet"*), o agente faz de 3 a 5 perguntas objetivas antes de sugerir qualquer comando ou ação.
2. **Separa fatos de suposições:** toda análise explicita o que foi **Confirmado** pelo usuário e o que foi **Assumido**, mostrando como cada premissa afeta o resultado.
3. **Calcula severidade com critério:** aplica a matriz **Impacto × Probabilidade** definida em `agent/knowledge/security-basics.md` (com regra de desempate priorizando evidência sobre exposição).
4. **Mapeia comportamentos no MITRE ATT&CK:** utiliza a lista de referência rápida do conhecimento e evita inventar IDs quando a técnica não está mapeada.
5. **Mantém postura estritamente defensiva:** nunca gera exploits, malware ou comandos ofensivos contra terceiros, e não sugere ações destrutivas sem considerar disponibilidade e preservação de evidências.

---

## Modos de operação

Dependendo do pedido do usuário, a skill direciona o atendimento para um de três fluxos:

### 1. Modo Triagem
Para analisar alertas, logs ou comportamentos suspeitos.
- Classifica o caso (`Evento`, `Alerta`, `Falso positivo`, `Suspeito` ou `Incidente`).
- Aplica a matriz de severidade (exceto para falsos positivos).
- Indica quais fontes de log e correlações verificar em seguida e o que mudaria a conclusão.

### 2. Modo Resposta
Para conduzir incidentes confirmados ou fortemente suspeitos, alinhado ao **NIST SP 800-61r3** e **NIST CSF 2.0**.
- Orienta gestão e escalonamento.
- Prioriza **preservação de evidências** antes da contenção.
- Sugere **contenção reversível** antes de medidas destrutivas (avaliando RTO/disponibilidade).
- Orienta erradicação, critérios para recuperação, sinalização de comunicação (ex.: LGPD) e lições aprendidas.

### 3. Modo Detecção
Para criar, revisar ou validar regras de detecção e hipóteses de *threat hunting*.
- Define técnica MITRE-alvo, hipótese e fontes de log necessárias.
- Descreve a lógica da regra primeiro em linguagem natural (e em sintaxe específica se a plataforma for informada).
- Lista falsos positivos esperados e propõe validação com **atividade benigna e controlada** em laboratório próprio.

---

## Exemplos de uso

- **Contexto vago (aciona perguntas de contexto primeiro):**
  > *"Tenho um servidor Ubuntu de laboratório exposto na internet e notei atividade estranha. O que eu faço?"*
- **Triagem de alerta:**
  > *"Recebi um alerta de múltiplas tentativas de login SSH falhas seguidas de um login bem-sucedido em um servidor interno de laboratório. Como devo triar?"*
- **Engenharia de detecção:**
  > *"Quero criar uma regra de detecção para execução suspeita de PowerShell com `-EncodedCommand` no meu ambiente de testes."*

---

## Arquivos relacionados

- [`SKILL.md`](./SKILL.md) — Roteiro e regras seguidas pelo agente.
- [`../../agent/knowledge/security-basics.md`](../../agent/knowledge/security-basics.md) — Base de conhecimento (CID, triagem, matriz de severidade, NIST SP 800-61r3, MITRE ATT&CK e diretrizes de resposta).
- [`../../agent/persona.md`](../../agent/persona.md) — Personalidade e postura defensiva do mentor.
- [`../../AGENTS.md`](../../AGENTS.md) — Roteamento principal da skill no harness.