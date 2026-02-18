# 🖥️ Monitor de Recursos do Sistema (Real-Time)

Este projeto consiste em um script Python para **monitoramento continuo** de hardware. Ele captura metricas criticas do sistema, registra logs detalhados e emite alertas visuais baseados em niveis de utilizacao de CPU, Memoria RAM e Disco.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3.x**
* **PSUtil:** Biblioteca para recuperacao de informacoes do sistema.
* **Logging:** Registro de eventos em arquivos externos.

---

## 🚀 Funcionalidades

* ✅ **Deteccao Automatica:** Cria a pasta `logs/` automaticamente.
* 📅 **Logs Diarios:** Arquivos separados por data (ex: `monitoramento_real_YYYY-MM-DD.log`).
* ⚡ **Monitoramento Real:** Ciclos de verificacao a cada 5 segundos.
* 🚨 **Sistema de Alertas:** Niveis `INFO`, `WARNING` (Aviso) e `CRITICAL` (Critico).

---

## 📊 Regras de Monitoramento (Thresholds)

| Recurso | Aviso (WARNING) | Critico (CRITICAL) | Acao Sugerida |
| :--- | :--- | :--- | :--- |
| **CPU** | > 60% | > 80% | Verificar processos em background |
| **RAM** | > 70% | > 85% | Identificar vazamentos de memoria |
| **Disco** | > 75% | > 90% | Limpeza de arquivos temporarios |

---

## 💻 Como Usar

### 1. Execucao
Inicie o monitoramento rodando o seu arquivo principal:
```bash
python nome_do_seu_arquivo.py
```

### 2. Encerrar
Para parar o monitoramento, utilize o atalho **CTRL + C** no terminal.

---

## 📁 Estrutura do Projeto

```text
.
|-- seu_codigo.py       # Script principal
|-- README.md           # Documentacao (Este arquivo)
|-- logs/               # Registros historicos
```

*Desenvolvido para fins de automacao e monitoramento preventivo.*
