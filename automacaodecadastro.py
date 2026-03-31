import pyautogui
import time
def main():
    pyautogui.PAUSE = 1
    pyautogui.press("win")   
    pyautogui.write("chorme")
    pyautogui.press("enter")
    time.sleep(5)
    pyautogui.press("tab")
    pyautogui.press("enter")
    time.sleep(3)
    pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
    pyautogui.press("enter")
    time.sleep(10)
    pyautogui.click(x=608, y=379)# começou a logar
    pyautogui.write("conta.conta.")
    pyautogui.press("tab")
    pyautogui.write("senha.senha")
    pyautogui.press("tab")
    pyautogui.press("enter")    
    time.sleep(3)
    import pandas
    tabela = pandas.read_csv("produtos (1).csv")
    for linha in tabela.index:
        pyautogui.click(x=921, y=254)# começou a cadastrar
        codigo = str(tabela.loc[linha, "codigo"])#tabela.loc=localizar informção no python, str= transformar infomação em texto
        pyautogui.write(codigo)
        pyautogui.press("tab")

        marca = str(tabela.loc[linha, "marca"])
        pyautogui.write(marca)
        pyautogui.press("tab")

        tipo = str(tabela.loc[linha, "tipo"])
        pyautogui.write(tipo)
        pyautogui.press("tab")

        categoria = str(tabela.loc[linha, "categoria"])
        pyautogui.write(categoria)
        pyautogui.press("tab")

        preco = str(tabela.loc[linha, "preco_unitario"])
        pyautogui.write(preco)
        pyautogui.press("tab")

        custo = str(tabela.loc[linha, "custo"])
        pyautogui.write(custo)
        pyautogui.press("tab")

        obs = str(tabela.loc[linha, "obs"])
        if obs != "nan":
            pyautogui.write(obs)
        pyautogui.press("tab")
        pyautogui.press("enter")

        pyautogui.scroll(5000)

if __name__ == "__main__":
    main()