import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time
import urllib
import random




def main():
    # Importa a base de contatos e mídia
    midia = r"C:\programacao\projetoMensagemZap\files\imgs\masterclass-01.jpg"


    contatos_df = pd.read_excel("teste.xlsx")
    linkMasterclass = "https://www-zorzal-com-br.rds.land/masterclass"

    # Abre o navegador e acessa o WhatsApp Web
    navegador = abrir_navegador()

    # fecha a notificação inicial que aparece
    fechar_notificacao_inicial(navegador)
    
    # Espera o login ser concluído
    aguardar_elemento(navegador, by=By.ID, value="pane-side")

    # Envia mensagens
    enviar_mensagens(navegador, contatos_df, linkMasterclass, midia)

    print("Processo finalizado.")
    navegador.quit()


def abrir_navegador():
    navegador = webdriver.Chrome()
    navegador.get("https://web.whatsapp.com/")
    time.sleep(30)
    return navegador


def fechar_notificacao_inicial(driver, timeout=10):
    """
    Verifica se a notificação inicial do WhatsApp aparece e clica no botão para fechá-la.
    Espera até 'timeout' segundos para o elemento aparecer.
    """
    inicio = time.time()
    while time.time() - inicio < timeout:
        try:
            notificacao = driver.find_elements(
                By.XPATH, '//*[@id="app"]/div[1]/span[2]/div/div/div/div/div/div/div[1]/div/div[1]/span'
            )
            if notificacao:
                botao_fechar = driver.find_element(
                    By.XPATH, '//*[@id="app"]/div[1]/span[2]/div/div/div/div/div/div/div[2]/div/button'
                )
                botao_fechar.click()
                print("Notificação inicial encontrada e fechada.")
                return
            else:
                time.sleep(0.5)
        except:
            time.sleep(0.5)
    print("Nenhuma notificação inicial encontrada.")




def aguardar_elemento(driver, by, value, timeout=60):
    """Espera até que o elemento esteja presente na página ou até o timeout."""
    inicio = time.time()
    while len(driver.find_elements(by, value)) < 1:
        if time.time() - inicio > timeout:
            raise TimeoutError(f"Elemento '{value}' não encontrado após {timeout} segundos.")
        time.sleep(1)


def numero_invalido(driver, timeout=10):
    """
    Verifica se aparece a mensagem de número inválido.
    Retorna True se o elemento de erro for encontrado, False caso contrário.
    Espera até 'timeout' segundos para que o elemento apareça.
    """
    inicio = time.time()
    while time.time() - inicio < timeout:
        try:
            driver.find_element(By.XPATH, '//*[@id="app"]/div[1]/span[2]/div/span/div/div/div/div/div/div[1]')
            return True
        except:
            time.sleep(0.5)  # aguarda meio segundo antes de tentar de novo
    return False

def enviar_midia(driver, caminho_arquivo):
    """
    Anexa e envia uma mídia (imagem/vídeo) no chat aberto.
    """
    # 1. Clica no botão de clipe
    botao_clipe = driver.find_element(By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div/div[1]/button')
    botao_clipe.click()
    time.sleep(1)

    # 2. Localiza o input type=file (aceita imagens/vídeos) e envia o caminho do arquivo
    input_file = driver.find_element(By.CSS_SELECTOR, "input[accept*='image']")
    input_file.send_keys(caminho_arquivo)
    time.sleep(3)

    # 3. Envia a imagem
    botao_enviar = driver.find_element(By.XPATH, '//*[@id="app"]/div[1]/div[3]/div/div[2]/div[2]/span/div/div/div/div[2]/div/div[2]/div[2]/div/div/span')   
    botao_enviar.click()

def enviar_texto_chat(driver):
    """
    Função para enviar apenas a mensagem de texto no chat atual.
    Descomente a chamada a esta função se quiser enviar somente texto.
    Comente se quiser enviar apenas imagem com legenda.
    """
    try:
        caixa_texto = driver.find_element(
            By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div/div[3]/div/p/span'
        )
        caixa_texto.send_keys(Keys.ENTER)
    except Exception as e:
        print(f"Erro ao enviar mensagem de texto: {e}")



def enviar_mensagens(navegador, contatos_df, linkMasterclass, midia):
    for i in range(len(contatos_df)):
        nome = contatos_df.loc[i, "Nome"]
        numero = contatos_df.loc[i, "Número"]

        texto = urllib.parse.quote(
            f"Bom dia {nome}! Aqui está o link da Masterclass, aproveite enquanto ainda está aberta!\n{linkMasterclass}"
        )
        link = f"https://web.whatsapp.com/send?phone={numero}&text={texto}"

        navegador.get(link)
        aguardar_elemento(navegador, by=By.ID, value="pane-side")
        time.sleep(5)

        # Checa se o número é inválido
        if numero_invalido(navegador):
            print(f"Número inválido: {numero}. Pulando para o próximo.")
            time.sleep(5)
            continue  # pula para o próximo contato

        try:
            enviar_midia(navegador, midia)
            # caixa_texto = navegador.find_element(
            #     By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div/div[3]/div/p/span'
            # )
            # caixa_texto.send_keys(Keys.ENTER)
        except Exception as e:
            print(f"Erro ao enviar mensagem para {nome} ({numero}): {e}")
        
        tempo_aleatorio = random.uniform(10, 20)
        time.sleep(tempo_aleatorio)



# Execução principal
if __name__ == "__main__":
    main()





