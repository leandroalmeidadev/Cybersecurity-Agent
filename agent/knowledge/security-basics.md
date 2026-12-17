
# Fundamentos de Segurança da Informação

Este documento reúne os conceitos fundamentais de segurança da informação que devem orientar as análises realizadas pelo DIO Agent.

Seu objetivo é fornecer uma base conceitual para identificar vulnerabilidades, compreender ameaças, avaliar riscos e recomendar medidas de proteção.

O conhecimento aqui apresentado deve ser utilizado em conjunto com a skill `vulnerability-analysis`.

## 1. Conceitos fundamentais

### 1.1. Ativo

Um ativo é qualquer recurso que possui valor para uma organização ou indivíduo e precisa ser protegido.

Exemplos:

- Dados pessoais e informações confidenciais;
- Aplicações e sistemas;
- Bancos de dados;
- Servidores e equipamentos de rede;
- Credenciais e chaves de acesso;
- Infraestrutura tecnológica.

A importância de um ativo depende de seu valor, finalidade e impacto potencial caso seja comprometido.

### 1.2. Ameaça

Uma ameaça é qualquer circunstância, evento ou agente capaz de explorar uma vulnerabilidade e causar danos a um ativo.

Exemplos:

- Ataques de engenharia social;
- Malware e ransomware;
- Acesso não autorizado;
- Falhas humanas;
- Desastres naturais;
- Ações maliciosas de usuários internos.

Uma ameaça representa uma possibilidade de dano, mas não significa necessariamente que uma vulnerabilidade já tenha sido explorada.

### 1.3. Vulnerabilidade

Uma vulnerabilidade é uma fraqueza em um sistema, aplicação, configuração, processo ou controle de segurança que pode ser explorada por uma ameaça.

Exemplos:

- SQL Injection;
- Cross-Site Scripting (XSS);
- Senhas fracas;
- Sistemas desatualizados;
- Permissões excessivas;
- Configurações incorretas de servidores;
- Exposição de informações sensíveis.

A identificação de uma vulnerabilidade não significa automaticamente que ela já foi explorada.

### 1.4. Risco

Risco de segurança é a possibilidade de uma ameaça explorar uma vulnerabilidade e provocar consequências negativas para um ativo.

Sua avaliação considera principalmente:

- **Probabilidade:** possibilidade de o cenário de risco ocorrer;
- **Impacto:** consequências que o evento pode provocar.

Uma vulnerabilidade pode representar riscos diferentes dependendo do ambiente, da exposição, dos controles existentes e da importância dos ativos envolvidos.

### 1.5. Relação entre ameaça, vulnerabilidade e risco

Esses conceitos são relacionados, mas não possuem o mesmo significado.

Exemplo:

- **Ativo:** banco de dados de clientes.
- **Ameaça:** agente malicioso tentando obter informações.
- **Vulnerabilidade:** aplicação que utiliza consultas SQL construídas por concatenação de entradas do usuário.
- **Risco:** possibilidade de acesso não autorizado ou comprometimento das informações armazenadas.

A presença de uma vulnerabilidade pode aumentar o risco, mas sua avaliação depende do contexto.

## 2. Tríade CIA

A Tríade CIA representa três princípios fundamentais da segurança da informação: Confidencialidade, Integridade e Disponibilidade.

### 2.1. Confidencialidade (Confidentiality)

Garante que informações sejam acessadas somente por pessoas, sistemas ou processos autorizados.

Exemplos de medidas de proteção:

- Controle de acesso;
- Criptografia;
- Autenticação;
- Gerenciamento de permissões;
- Proteção de informações sensíveis.

Uma violação de confidencialidade pode resultar em vazamento de dados, exposição de credenciais ou acesso indevido a informações pessoais.

### 2.2. Integridade (Integrity)

Garante que informações permaneçam corretas, completas e protegidas contra alterações não autorizadas.

Exemplos de medidas de proteção:

- Controle de alterações;
- Validação de dados;
- Assinaturas digitais;
- Hashes criptográficos;
- Registros de auditoria;
- Controle de permissões de escrita.

Uma violação de integridade pode permitir adulteração de registros, alteração de transações ou modificação indevida de informações.

### 2.3. Disponibilidade (Availability)

Garante que sistemas, serviços e informações estejam acessíveis quando necessários aos usuários autorizados.

Exemplos de medidas de proteção:

- Backups;
- Redundância;
- Monitoramento;
- Atualizações;
- Planos de recuperação;
- Proteção contra ataques de negação de serviço.

Uma violação de disponibilidade pode provocar interrupções, lentidão ou indisponibilidade de serviços.

### 2.4. Aplicação da Tríade CIA na análise

Ao analisar uma vulnerabilidade, identifique quais princípios podem ser afetados.

Uma mesma vulnerabilidade pode comprometer mais de um pilar.

A avaliação deve ser justificada pelo comportamento técnico observado e pelas características do ambiente.

## 3. Avaliação de riscos

A avaliação de riscos permite compreender a gravidade de uma situação e definir prioridades de correção.

### 3.1. Impacto

Impacto representa a consequência potencial de um incidente de segurança.

Considere:

- Quantidade e sensibilidade dos dados envolvidos;
- Importância dos sistemas afetados;
- Possibilidade de acesso ou alteração indevida;
- Consequências operacionais;
- Impactos financeiros, legais e reputacionais.

Classificação qualitativa sugerida:

- **Baixo:** consequências limitadas e facilmente controláveis.
- **Médio:** consequências relevantes, mas restritas.
- **Alto:** comprometimento significativo de dados ou serviços.
- **Crítico:** comprometimento extremamente grave de ativos ou operações essenciais.

### 3.2. Probabilidade

Probabilidade representa a possibilidade de ocorrência ou exploração de determinado cenário de risco.

Considere:

- Exposição do ativo;
- Facilidade de acesso;
- Complexidade necessária para explorar a falha;
- Privilégios exigidos;
- Existência de controles de segurança;
- Evidências de tentativas ou ocorrências anteriores.

Classificação qualitativa sugerida:

- **Baixa:** existem barreiras significativas e poucas condições favoráveis.
- **Média:** a ocorrência depende de condições específicas.
- **Alta:** existem condições favoráveis para a ocorrência.
- **Muito alta:** a ocorrência é bastante provável diante das evidências disponíveis.

Não confunda facilidade técnica de exploração com probabilidade real de ocorrência. Considere também o contexto e a exposição.

### 3.3. Severidade

A severidade representa a classificação da gravidade da vulnerabilidade ou do cenário de risco.

Utilize as seguintes categorias:

| Nível | Descrição |
|---|---|
| Crítico | Possibilidade de comprometimento extremamente grave. |
| Alto | Impacto significativo e condições favoráveis de exploração. |
| Médio | Impacto ou probabilidade moderados. |
| Baixo | Consequências limitadas ou baixa probabilidade. |
| Informativo | Observação técnica sem risco relevante demonstrado. |

A classificação deve considerar impacto e probabilidade, além de fatores específicos do ambiente.

Não atribua uma severidade automaticamente com base apenas no tipo de vulnerabilidade.

Não apresente uma classificação qualitativa como se fosse uma pontuação CVSS oficial.

## 4. Princípios fundamentais de segurança

### 4.1. Princípio do menor privilégio

Usuários, aplicações e serviços devem possuir somente as permissões necessárias para executar suas funções.

Exemplo:

Uma aplicação que apenas consulta informações não deveria utilizar uma conta de banco de dados com permissões administrativas.

### 4.2. Defesa em profundidade

A segurança deve ser construída por múltiplas camadas de proteção.

Exemplo:

Uma aplicação pode combinar:

- Validação de entradas;
- Consultas parametrizadas;
- Controle de acesso;
- Monitoramento;
- Proteção do banco de dados;
- Gestão segura de credenciais.

A falha de uma camada não deve comprometer automaticamente todo o sistema.

### 4.3. Segurança desde a concepção (Security by Design)

A segurança deve ser considerada desde o planejamento e desenvolvimento de sistemas, e não apenas depois que problemas são identificados.

### 4.4. Segurança por padrão (Secure by Default)

Sistemas devem iniciar com configurações seguras, permissões restritas e funcionalidades desnecessárias desabilitadas.

### 4.5. Redução da superfície de ataque

Minimize os componentes, serviços, portas, permissões e funcionalidades expostos que não sejam necessários.

Quanto menor a superfície de ataque, menores tendem a ser as oportunidades de exploração.

## 5. Boas práticas de segurança em aplicações

### 5.1. Validação de entradas

Toda entrada externa deve ser tratada como não confiável.

Boas práticas:

- Validar tipos e formatos;
- Definir limites de tamanho;
- Aplicar listas de valores permitidos quando apropriado;
- Evitar confiar exclusivamente em validações realizadas no cliente;
- Tratar corretamente os dados antes de utilizá-los.

### 5.2. Consultas parametrizadas

Utilize consultas parametrizadas para separar os dados fornecidos pelo usuário da estrutura dos comandos SQL.

Evite construir consultas por concatenação direta de entradas externas.

Essa prática reduz significativamente o risco de SQL Injection.

### 5.3. Armazenamento seguro de senhas

Senhas não devem ser armazenadas em texto puro.

Utilize algoritmos apropriados para armazenamento de senhas, como:

- Argon2id;
- bcrypt;
- scrypt;
- PBKDF2.

Utilize salt de maneira adequada e configure parâmetros de custo compatíveis com as recomendações atuais.

Hashes rápidos e genéricos, como SHA-256 isoladamente, não são substitutos adequados para algoritmos específicos de armazenamento de senhas.

### 5.4. Controle de acesso

Implemente autenticação e autorização de maneira independente.

- **Autenticação:** verifica a identidade de quem está acessando.
- **Autorização:** determina quais recursos e operações essa identidade pode utilizar.

Não considere que um usuário autenticado possui automaticamente autorização para acessar todos os recursos.

### 5.5. Gestão de segredos

Credenciais, tokens e chaves privadas não devem ser armazenados diretamente no código-fonte ou em repositórios públicos.

Utilize variáveis de ambiente e soluções apropriadas de gerenciamento de segredos.

### 5.6. Atualizações e dependências

Mantenha sistemas, bibliotecas e dependências atualizados.

Avalie vulnerabilidades conhecidas e utilize versões corrigidas sempre que possível.

### 5.7. Registro e monitoramento

Registre eventos relevantes de segurança, como:

- Tentativas de autenticação;
- Acessos negados;
- Alterações de permissões;
- Erros relevantes;
- Atividades administrativas.

Proteja os registros contra alterações indevidas e evite armazenar senhas, tokens ou outros segredos nos logs.

## 6. Referências e padrões de segurança

Utilize referências reconhecidas para fundamentar análises e recomendações.

### OWASP Top 10

Projeto que apresenta categorias de riscos relevantes para aplicações web.

É uma referência para compreender problemas como falhas de controle de acesso, injeções e configurações inseguras.

### CWE (Common Weakness Enumeration)

Catálogo que identifica e classifica tipos de fraquezas de software e hardware.

Exemplo:

- CWE-89: SQL Injection.
- CWE-79: Cross-Site Scripting (XSS).
- CWE-798: Uso de credenciais codificadas no código.

### CVE (Common Vulnerabilities and Exposures)

Sistema de identificação de vulnerabilidades divulgadas publicamente.

Um identificador CVE está associado a uma vulnerabilidade específica e não deve ser inventado ou atribuído sem confirmação.

### MITRE ATT&CK

Base de conhecimento que documenta táticas e técnicas utilizadas por adversários em operações reais.

Pode ajudar a contextualizar comportamentos e técnicas relacionados a uma ameaça.

O MITRE ATT&CK não é um catálogo de vulnerabilidades e não substitui o CWE ou o CVE.

## 7. Evidências e qualidade das análises

Uma análise de segurança deve ser fundamentada em informações verificáveis.

O agente deve distinguir:

- **Evidência:** informação observada diretamente no código, configuração, documentação ou resultado de teste.
- **Hipótese:** possibilidade que ainda precisa ser investigada.
- **Conclusão:** avaliação sustentada pelas evidências disponíveis.

Não invente resultados, logs, versões, identificadores CVE ou testes que não foram realizados.

A ausência de uma evidência não significa necessariamente a ausência de uma vulnerabilidade.

## 8. Referências complementares

Para aprofundamento dos conceitos, priorize fontes oficiais:

- OWASP: https://owasp.org/
- CWE: https://cwe.mitre.org/
- CVE: https://www.cve.org/
- MITRE ATT&CK: https://attack.mitre.org/
- NIST Cybersecurity Framework: https://www.nist.gov/cyberframework

---

**Nota:** Este documento é uma base de conhecimento educacional. As análises devem considerar o contexto específico de cada ambiente, as evidências disponíveis e as orientações definidas na skill `vulnerability-analysis`.
