import pyautogui
import time


def iniciar_automacao():
    print("Não mexa no mouse ou teclado durante a automação.")
    print("A automação começará em 5 segundos...")
    time.sleep(5)

    pyautogui.PAUSE = 1

    try:
        # Abrir o menu Iniciar
        pyautogui.press("win")

        # Abrir o Chrome
        pyautogui.write("chrome")
        pyautogui.press("enter")

        # espera o Chrome abrir
        time.sleep(5)

        # Acessar o site do Google
        pyautogui.write("https://www.google.com")
        pyautogui.press("enter")

        # Espera o Google carregar
        time.sleep(5)

        # Digitar a pesquisa
        pyautogui.write("Automação de tarefas com Python")
        pyautogui.press("enter")

        print("Automação concluída com sucesso!")
    except Exception as e:
        print(f"Ocorreu um erro durante a automação: {e}")


if __name__ == "__main__":
    iniciar_automacao()