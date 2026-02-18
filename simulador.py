import psutil
import logging
from datetime import datetime
import os
import time

# Configuração do log
os.makedirs("logs", exist_ok=True)
data_atual = datetime.now().strftime("%Y-%m-%d")
log_filename = f"logs/monitoramento_real_{data_atual}.log"

logging.basicConfig(
    filename=log_filename,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
     encoding="utf-8"
)

# Função para verificar e registrar alertas reais
def verificar_status():
    cpu = psutil.cpu_percent(interval=1)
    memoria = psutil.virtual_memory().percent
    disco = psutil.disk_usage('/').percent

    if cpu > 80:
        logging.critical(f"CPU em {cpu:.2f}% | Ação: Acionar equipe de infraestrutura.")
    elif cpu > 60:
        logging.warning(f"CPU em {cpu:.2f}% | Ação: Monitorar uso.")

    if memoria > 85:
        logging.critical(f"Memória RAM em {memoria:.2f}% | Ação: Verificar serviços pesados.")
    elif memoria > 70:
        logging.warning(f"Memória RAM em {memoria:.2f}% | Ação: Analisar consumo.")

    if disco > 90:
        logging.critical(f"Disco em {disco:.2f}% | Ação: Liberar espaço urgente.")
    elif disco > 75:
        logging.warning(f"Disco em {disco:.2f}% | Ação: Revisar arquivos desnecessários.")

    logging.info(f"Status atual: CPU={cpu:.2f}% | RAM={memoria:.2f}% | Disco={disco:.2f}%")

# Loop de simulação contínua (Ctrl+C para sair)
if __name__ == "__main__":
    print("🔍 Monitoramento real iniciado (CTRL+C para parar)")
    try:
        while True:
            verificar_status()
            time.sleep(5)
    except KeyboardInterrupt:
        print(f"✅ Monitoramento encerrado. Log salvo em: {log_filename}")
