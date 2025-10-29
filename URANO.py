# ----------------------------
# --------- DC ----------
# ----------------------------

import os
import time
import requests
from colorama import Fore, Style, init

init()

# ASCII art
ascii_art = """
██╗   ██╗██████╗  █████╗ ███╗   ██╗ ██████╗ 
██║   ██║██╔══██╗██╔══██╗████╗  ██║██╔═══██╗
██║   ██║██████╔╝███████║██╔██╗ ██║██║   ██║
██║   ██║██╔══██╗██╔══██║██║╚██╗██║██║   ██║
╚██████╔╝██║  ██║██║  ██║██║ ╚████║╚██████╔╝
 ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝ 
                                            
"""

def send_webhook_message(webhook_url, message):
    payload = {
        "content": message
    }
    response = requests.post(webhook_url, json=payload)
    if response.status_code == 204:
        print(f"{Fore.GREEN}[+] TERMUX ESTA SPAMANDO...{Style.RESET_ALL}")
    else:
        print(f"{Fore.RED}Falha ao enviar a mensagem.{Style.RESET_ALL}")

def start_attack():
    print(Fore.BLUE + ascii_art + Style.RESET_ALL)
    webhook_url = input("Insira o URL do webhook: ")
    channel_id = input("Insira o ID do canal: ")
    server_id = input("Insira o ID do servidor: ")
    message = input("Insira a mensagem a ser spamada: ")
    
    print(f"{Fore.RED}[+] ALVO INDENTIFICADO HEHEHE{Style.RESET_ALL}")
    while True:
        send_webhook_message(webhook_url, message)
        time.sleep(0.3) 

if __name__ == "__main__":
    start_attack()
