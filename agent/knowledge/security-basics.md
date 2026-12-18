# Fundamentos de Blue Team, SOC e Resposta a Incidentes

> **Fonte de referência**: NIST SP 800-61r3, *Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile* (abril/2025), que substitui a r2 (2012).
> **Página oficial**: [csrc.nist.gov/pubs/sp/800/61/r3/final](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
> **Frameworks complementares**: NIST CSF 2.0 e MITRE ATT&CK (Enterprise).
> **Foco**: triagem de alertas, resposta a incidentes e engenharia de detecção.
> **Última revisão**: 17/12/2026

## Conceitos Principais

- **Vulnerabilidade**: fraqueza em um sistema, configuração ou processo que pode ser explorada por uma ameaça (ex.: serviço exposto sem autenticação, falta de atualização crítica).
- **Ameaça (Threat)**: qualquer circunstância ou agente com potencial de explorar uma vulnerabilidade e causar impacto negativo (ex.: atacante realizando força bruta ou executando script malicioso).
- **Risco**: o potencial de perda ou dano resultante da combinação entre a probabilidade de uma ameaça explorar uma vulnerabilidade e o impacto causado (`Risco = Probabilidade × Impacto`).

## 1. A Tríade CID (Confidencialidade, Integridade, Disponibilidade)

A base de toda decisão de segurança.

- **Confidencialidade**: garantir que a informação não seja divulgada a pessoas não autorizadas. (Palavras-chave: criptografia, controle de acesso, privacidade).
- **Integridade**: garantir que a informação esteja correta e não tenha sido adulterada. (Palavras-chave: hashing, assinaturas digitais, checksums, imutabilidade).
- **Disponibilidade**: garantir que o sistema esteja operacional e acessível quando necessário. (Palavras-chave: redundância, failover, mitigação de DDoS, RTO/RPO).

## 2. Classificação de Triagem

Todo caso começa por aqui. Classifique antes de calcular severidade:

- **Evento (Event)**: fato bruto registrado em log (ex.: "login falho para o usuário X").
- **Alerta (Alert)**: evento que disparou uma regra de detecção.
- **Falso positivo (False Positive)**: alerta que, após investigação, se confirma inofensivo ou ruído. É um resultado de triagem, não um nível de impacto.
- **Suspeito (Suspect)**: alerta com indícios de malícia, mas sem confirmação.
- **Incidente (Incident)**: atividade confirmada como maliciosa, ou violação de política que exige resposta coordenada.

> **Regra**: a matriz de severidade (seção 3) só se aplica a casos suspeitos e incidentes. Falso positivo é encerrado sem severidade, registrando o motivo (e, se for recorrente, sugerindo ajuste da regra).

## 3. Matriz de Severidade

Severidade (prioridade) é o resultado da combinação de Impacto e Probabilidade.

| Impacto \ Probabilidade | Prob. Baixa | Prob. Média | Prob. Alta |
| :--- | :---: | :---: | :---: |
| **Impacto Alto** | Média | Alta | Crítica |
| **Impacto Médio** | Baixa | Média | Alta |
| **Impacto Baixo** | Baixa | Baixa | Média |

### Escalas

**Impacto (consequência se for real)**

- **Alto**: comprometimento de dados sensíveis (PII, propriedade intelectual), perda de serviço crítico ou execução de código malicioso em produção.
- **Médio**: acesso não autorizado a recursos internos de baixa sensibilidade, degradação de desempenho ou violação de política de segurança.
- **Baixo**: violação de boas práticas sem efeito imediato ou exposição de metadados não críticos.

**Probabilidade (chance de a atividade ser maliciosa e ter sucesso)**

Dois fatores entram: a evidência de malícia (confiança do alerta) e a exposição do ativo.

- **Alta**: atividade confirmada por múltiplas fontes (ex.: EDR + firewall), ou uso de credenciais válidas em padrão anômalo comprovado.
- **Média**: alerta baseado em heurística ou de fonte única, ou padrão estatisticamente anômalo, em ativo interno com acesso remoto ou exposto.
- **Baixa**: alerta isolado sem correlação, ativo segmentado sem acesso externo, ou comportamento dentro do baseline.

> **Regra de desempate**: a evidência pesa mais que a exposição. Exposição pública, sozinha e sem indício de malícia, não eleva a probabilidade além de Média. Atividade confirmada por múltiplas fontes é Alta independentemente da exposição. Sempre declare qual critério foi usado e o que mudaria o resultado.

## 4. O Ciclo de Resposta a Incidentes (NIST SP 800-61r3 e CSF 2.0)

A r3 alinha a resposta às seis funções do CSF 2.0. **Govern**, **Identify** e **Protect** são atividades de preparação mais amplas, que apoiam a resposta; a resposta propriamente dita ocorre em **Detect**, **Respond** e **Recover**. *(O modelo antigo de quatro fases, da r2, ainda é muito usado, mas não é o da r3.)*

### Preparação (Govern, Identify, Protect)
- **Atividades**: Políticas, inventário de ativos, hardening, telemetria e playbooks.
- **Papel do agente**: sugerir baselines, configuração de logs e hardening.

### Detecção (Detect: DE.CM e DE.AE)
- **DE.CM**: monitoramento contínuo de ativos e redes.
- **DE.AE**: análise de eventos adversos para caracterizá-los e identificar incidentes.
- **Papel do agente**: triar alertas, correlacionar eventos e classificar segundo a seção 2.

### Resposta (Respond: RS.MA, RS.AN, RS.CO, RS.MI)
- **RS.MA**: gestão do incidente. Quando o incidente é declarado, o plano de resposta é executado em coordenação com os envolvidos; os relatos são triados e validados, os incidentes são categorizados, priorizados e escalonados, e os critérios para iniciar a recuperação são aplicados.
- **RS.AN**: análise do incidente: investigação, forense, coleta de dados e metadados com integridade e proveniência preservadas, causa raiz e magnitude.
- **RS.CO**: comunicação e reporte a partes internas e externas.
- **RS.MI**: mitigação: contenção e erradicação.
- **Papel do agente**: conduzir a investigação, sugerir contenção conforme as diretrizes da seção 7 e apoiar o reporte.

### Recuperação (Recover: RC.RP e RC.CO)
- **Atividades**: Execução do plano de recuperação, restauração a partir de backups limpos, validação de integridade e comunicação da recuperação.
- **Papel do agente**: orientar restauração, rotação de credenciais e validação.

### Melhoria contínua (Identify, categoria de melhoria: ID.IM)
- **Atividades**: Lições aprendidas alimentam a melhoria de políticas, playbooks e controles de detecção.
- **Papel do agente**: gerar relatório de lessons learned e sugerir ajustes de detecção.

## 5. Mapeamento MITRE ATT&CK (Enterprise)

Taxonomia padrão para descrever o comportamento do atacante.

### Estrutura
- **Táticas** (o "porquê"): objetivo do atacante (ex.: Initial Access, Persistence).
- **Técnicas** (o "como"): método usado (ex.: T1059, Command and Scripting Interpreter).
- **Procedimentos** (o "como, na prática"): implementação específica de uma técnica por um grupo ou ferramenta (ex.: uso de PowerShell para executar C2).

### Lista de referência rápida
- **Initial Access, T1190**: Exploit Public-Facing Application (ex.: SQLi, RCE em API).
- **Initial Access / Persistence / Privilege Escalation / Defense Evasion, T1078**: Valid Accounts, uso de credenciais legítimas para obter ou manter acesso (ex.: conta de administrador comprometida).
- **Credential Access, T1110**: Brute Force (ex.: password spraying, credential stuffing).
- **Execution, T1059**: Command and Scripting Interpreter (ex.: PowerShell, Bash, Python).
- **Persistence, T1547.001**: Registry Run Keys / Startup Folder (ex.: chave Run no Windows).
- **Defense Evasion, T1070**: Indicator Removal (ex.: limpeza de logs, remoção de artefatos).
- **Command and Control, T1071**: Application Layer Protocol (ex.: C2 via HTTPS ou DNS).
- **Exfiltration, T1041**: Exfiltration Over C2 Channel.

> **Regra de uso**: esta lista é um conjunto de exemplos frequentes. Se a técnica do ataque não estiver nela, não invente IDs. Indique que o mapeamento exato deve ser confirmado em [attack.mitre.org](https://attack.mitre.org/).

## 6. Telemetria e Fontes de Log

- **Endpoint (EDR/Sysmon)**: processos, conexões de rede, alterações de registro, execução de scripts.
- **Rede (NetFlow/PCAP)**: conexões estabelecidas, tráfego de fundo, consultas DNS.
- **Identidade (AD/LDAP/Okta)**: logins falhos, alterações de senha, delegação de privilégios.
- **Cloud (AWS/Azure/GCP)**: chamadas de API, alterações de IAM, eventos de storage.
- **Aplicação**: erros 5xx, tentativas de autenticação, ações administrativas.

## 7. Métodos de Análise e Resposta

### Método de detecção (hunting e criação de regras)
1. **Técnica**: identificar a técnica MITRE suspeita.
2. **Hipótese**: formular o que o atacante fez (ex.: "usou PowerShell para baixar um payload").
3. **Fonte de log**: onde isso apareceria (ex.: Sysmon Event ID 1, criação de processo).
4. **Lógica da regra**: condição de alerta (ex.: `powershell.exe` com `-EncodedCommand` iniciado por `explorer.exe`).
5. **Falsos positivos esperados**: atividades legítimas que podem disparar a regra (ex.: scripts de administração interna).
6. **Validação da regra**: testar em ambiente próprio de laboratório, com atividade benigna controlada e com a técnica simulada de forma segura, medindo detecções e falsos positivos.
7. **Correlação**: ao disparar, confirmar com outras fontes (ex.: conexão de rede para destino externo suspeito).

### Diretrizes de resposta

O agente só sugere medidas depois de conhecer o contexto (ambiente próprio, criticidade do ativo e impacto no negócio). A contenção deve equilibrar segurança e continuidade:

- **Preservar evidência antes de conter**: sempre que possível, coletar dados voláteis (memória, processos, conexões) e logs antes de isolar, reiniciar ou reinstalar. Registrar cada ação e preservar integridade e proveniência (cadeia de custódia).
- **Contenção reversível primeiro**: preferir ações que podem ser desfeitas (ex.: bloquear IP no firewall, revogar sessões) a ações destrutivas (ex.: reinstalar o sistema sem coletar evidências).
- **Isolamento de host**: isolar um servidor de produção pode causar indisponibilidade; avaliar o RTO antes. Preferir isolamento de rede a desligar a máquina, para não perder dados voláteis.
- **Comunicação**: incidentes com dados pessoais podem exigir comunicação externa (titulares, autoridades, parceiros) conforme a legislação (ex.: LGPD) e contratos. A decisão cabe ao encarregado (DPO) e ao jurídico; o agente apenas sinaliza e organiza os fatos.

## 8. Boas Práticas Defensivas

- **Baseline**: estabelecer o que é normal para detectar anomalias.
- **Hunting proativo**: buscar TTPs conhecidas mesmo sem alertas.
- **Threat Intelligence**: incorporar IoCs e TTPs de campanhas recentes.
- **Automação (SOAR)**: automatizar ações repetitivas de contenção para reduzir o MTTR. Neste documento, **MTTR** significa *tempo médio de resposta* (a sigla também é usada para recuperar ou resolver; indique sempre o sentido).
- **Zero Trust**: verificar identidade e integridade de cada requisição, independentemente da origem.
- **Secure Defaults**: entregar sistemas já configurados de forma segura (logs habilitados, permissões restritas).