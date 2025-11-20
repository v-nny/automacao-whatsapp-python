import pywhatkit
import time
from datetime import datetime

# --- CONFIGURAÇÕES OBRIGATÓRIAS ---

# 1. Substitua pelo NÚMERO DE TELEFONE COMPLETO (com código do país e DDD, sem símbolos)
# EX: "+5599999999999"
NUMERO_DESTINO = "+5575981109252" 

# 2. Defina a MENSAGEM que será enviada
MENSAGEM = "Olá! Esta é uma mensagem de teste enviada por automação em Python (pywhatkit)."

# --- Lógica de Agendamento (2 minutos no futuro) ---

agora = datetime.now()
HORA = agora.hour
MINUTO = agora.minute + 2

# Ajusta hora e minuto se o agendamento cair no próximo minuto ou dia
if MINUTO >= 60:
    HORA += 1
    MINUTO -= 60
if HORA >= 24:
    HORA = 0
    
print(f"Mensagem agendada para: {HORA:02d}:{MINUTO:02d}")
print("O script irá abrir o navegador e aguardar o horário de envio.")

try:
    # A função sendwhatmsg abrirá o WhatsApp Web no seu navegador 
    # e enviará a mensagem no horário agendado.
    pywhatkit.sendwhatmsg(NUMERO_DESTINO, MENSAGEM, HORA, MINUTO)
    
except Exception as e:
    print(f"Ocorreu um erro: {e}")
    print("Verifique se o número está no formato correto e se você está logado no WhatsApp Web.")