import time
import schedule
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def realizar_login():

    try:
        servico = Service(ChromeDriverManager().install())
        navegador = webdriver.Chrome(service=servico)
        
        ############# LOGIN NA PLATAFORMA #######################################################

        # ---------- SITE -----------------------------------------------------------------------
        navegador.get("https://aguservicos.agu.gov.br/")
        
        # ---------- EMAIL -----------------------------------------------------------------------
        navegador.find_element(By.XPATH, '//*[@id="login_normal"]/div[3]/div[2]/a/div[2]').click()
        wait = WebDriverWait(navegador, 10)
        email = wait.until(
            EC.element_to_be_clickable((By.XPATH, '//*[@id="i0116"]'))
        )
        email.send_keys("example_email@example.com")
        # ----------------------------------------------------------------------------------------

        # ---------- SENHA -----------------------------------------------------------------------
        navegador.find_element(By.XPATH, '//*[@id="idSIButton9"]').click()
        senha = wait.until(
            EC.element_to_be_clickable((By.XPATH, '//*[@id="i0118"]'))
        )
        senha.send_keys("password@example.com")
        senha.send_keys(Keys.ENTER)
        # ----------------------------------------------------------------------------------------

        ##########################################################################################
        
        print("Login realizado com sucesso!")
        
        time.sleep(10)
        
    except Exception as e:
        print(f"Ocorreu um erro durante o login: {e}")
    finally:
        try:
           navegador.quit()
           print("Navegador fechado.")
        except:
           pass


schedule.every().monday.at("09:00").do(realizar_login)
schedule.every().tuesday.at("09:00").do(realizar_login)
schedule.every().wednesday.at("09:00").do(realizar_login)
schedule.every().thursday.at("09:00").do(realizar_login)
schedule.every().friday.at("09:00").do(realizar_login)

print("Serviço de agendamento iniciado. O script rodará de segunda a sexta às 09:00.")
print("Mantenha este terminal aberto para que o agendamento funcione.")


# while True:
#    schedule.run_pending()
#    time.sleep(60) 