# DIO Agent — Security Specialist

An educational specialization of the DIO Agent focused on Cybersecurity, Vulnerability Analysis, and Secure Software Development.

This project extends the original DIO Agent with a security-focused persona, a cybersecurity knowledge base, and a dedicated vulnerability analysis skill.

## Project Overview

The **DIO Agent — Security Specialist** is an AI-powered cybersecurity mentor designed to help students understand security concepts, investigate vulnerabilities, evaluate risks, and learn secure development practices.

Instead of simply providing solutions, the agent follows a structured learning approach: it explains the technical problem, analyzes its potential impact, recommends appropriate remediation, and helps validate security improvements.

This project was developed as an educational specialization of the original [DIO Agent](https://github.com/digitalinnovationone/dio-agent).

## Core Components

### 1. Security Persona

The file `agent/persona.md` defines the agent's identity as a cybersecurity mentor.

It establishes its areas of expertise, communication style, teaching methodology, and approach to security analysis.

### 2. Security Knowledge Base

The file `agent/knowledge/security-basics.md` provides foundational cybersecurity concepts, including:

- Information Security principles.
- Confidentiality, Integrity, and Availability (CIA Triad).
- Threats, vulnerabilities, and risks.
- Application Security (AppSec).
- Secure software development practices.
- Security analysis references and terminology.

### 3. Vulnerability Analysis Skill

The skill `skills/vulnerability-analysis/SKILL.md` defines a structured methodology for investigating security vulnerabilities.

Its workflow includes:

1. Understanding the context and authorization.
2. Explaining the vulnerability.
3. Investigating its technical cause.
4. Evaluating potential risks and impacts.
5. Consulting relevant security references.
6. Recommending remediation.
7. Validating the correction.
8. Reinforcing the student's understanding.

## Getting Started

### Requirements

- Python 3.
- [Hermes Agent](https://github.com/NousResearch/hermes-agent).
- Git.

### Clone the Repository

```bash
git clone https://github.com/leandroalmeidadev/dio-agent-security-specialist.git

cd dio-agent-security-specialist
```

### Run the SQL Injection Laboratory

```bash
python3 agent/app.py
```

The application uses Python's built-in SQLite library and does not require Flask or external database dependencies.

## Security Specialization

The project focuses on teaching cybersecurity through practical analysis and structured explanations.

The agent is designed to:

- Identify potential vulnerabilities in source code.
- Explain the root cause of security weaknesses.
- Evaluate confidentiality, integrity, and availability impacts.
- Discuss relevant security standards and references.
- Recommend secure coding practices.
- Validate proposed corrections when authorized to do so.

The agent distinguishes between confirmed evidence, assumptions, and conclusions. It should not invent test results, vulnerability scores, or security references.

## Practical Lab — SQL Injection

A practical SQL Injection laboratory was developed using Python and SQLite.

The initial application contained an intentional vulnerability in its authentication function: user input was directly interpolated into an SQL query using an f-string.

The Security Specialist agent analyzed the code, identified the vulnerability, explained its technical cause, evaluated potential impacts, and proposed a correction.

### Remediation

The vulnerable query was replaced with a parameterized SQL statement.

The corrected implementation uses placeholders (`?`) and passes user input separately through `cursor.execute()`.

This prevents user-provided values from being interpreted as part of the SQL command.

### Validation

The correction was tested in a temporary database:

- Valid credentials were accepted.
- Incorrect credentials were rejected.
- SQL Injection-shaped input was rejected.

The laboratory also highlights a separate security concern: storing passwords in plaintext. This issue requires its own remediation and is not solved by parameterized queries.

## Project Demonstration

The following screenshots document the vulnerability analysis workflow, from identifying the original security weakness to applying and validating the correction.

### 1. SQL Injection Vulnerability

The original authentication function directly interpolated user input into the SQL query, creating an SQL Injection vulnerability.

![SQL Injection Vulnerability](images/SQLInjection-Vulnerabilidade.png)

### 2. Vulnerability Analysis

The agent examines the source code, identifies the vulnerable implementation, explains the technical cause, and evaluates potential security impacts.

![Vulnerability Analysis](images/Relatorio-Analise.png)

### 3. Security Remediation

The agent applies a correction using parameterized queries, separating user input from the SQL command.

![Security Remediation](images/Correção-da-Vulnerabilidade.png)

### 4. Corrected Implementation

The final code uses SQL placeholders and passes the username and password as separate parameters.

![Corrected Code](images/Codigo-Corrigido.png)

## Technologies and References

### Technologies

- Python
- SQLite
- Hermes Agent
- Markdown
- Git and GitHub

### Security References

- [OWASP Top 10 — A03:2021 Injection](https://owasp.org/Top10/A03_2021-Injection/)
- [CWE-89 — SQL Injection](https://cwe.mitre.org/data/definitions/89.html)

## Project Goals

The main goals of this project are:

- Explore AI agent customization through personas, knowledge bases, and skills.
- Apply cybersecurity concepts to practical programming scenarios.
- Develop a structured methodology for vulnerability analysis.
- Understand the importance of secure coding practices.
- Use AI as a learning assistant for cybersecurity education.

## Security and Responsible Use

This project is intended for educational and defensive cybersecurity purposes.

Security testing should only be performed in environments owned by the user or where explicit authorization has been granted.

The SQL Injection laboratory is designed for controlled local experimentation and learning.

## Acknowledgments

This project was developed as an educational extension of the original [DIO Agent](https://github.com/digitalinnovationone/dio-agent).

Thanks to DIO for providing the original project and learning challenge.

## Author

**Leandro Almeida**

- GitHub: [@leandroalmeidadev](https://github.com/leandroalmeidadev)
- LinkedIn: [Leandro Almeida](https://www.linkedin.com/in/leandroalmeidajr/)