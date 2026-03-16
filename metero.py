import tkinter as tk
import requests

API_LOC = "https://ipinfo.io/json"

def buscar_clima():
    # Localização pelo IP
    loc = requests.get(API_LOC).json()
    latitude, longitude = loc["loc"].split(",")
    cidade = loc["city"]

    # Clima pela Open-Meteo
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"
    dados = requests.get(url).json()
    clima = dados["current_weather"]

    resultado["text"] = f"{cidade}\nTemperatura: {clima['temperature']}°C\nVento: {clima['windspeed']} km/h"

# Criar janela
janela = tk.Tk()
janela.title("App de Clima")

botao = tk.Button(janela, text="Ver Clima Agora", command=buscar_clima)
botao.pack(pady=10)

resultado = tk.Label(janela, text="", font=("Arial", 14))
resultado.pack(pady=20)

janela.mainloop()
