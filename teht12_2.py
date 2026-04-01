import requests


API_KEY = "c3ca1bbfc4653d2ebadbe3420b34b1bf"

# Pääohjelma
print("=== SÄÄHAKU ===")
paikkakunta = input("Syötä paikkakunnan nimi: ").strip()

if not paikkakunta:
    print("Et antanut paikkakunnan nimeä.")
else:
    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={paikkakunta}"
        f"&appid={API_KEY}"
        f"&units=metric"      
        f"&lang=fi"
    )

    try:
        vastaus = requests.get(url)
        vastaus.raise_for_status()

        data = vastaus.json()

        if data.get("cod") != 200:
            print(f"Virhe: Paikkakuntaa '{paikkakunta}' ei löytynyt.")
        else:
            kuvaus = data["weather"][0]["description"].capitalize()
            lampotila = data["main"]["temp"]         

            print("\n--- SÄÄTIEDOT ---")
            print(f"Paikkakunta:     {paikkakunta.capitalize()}")
            print(f"Säätilan kuvaus: {kuvaus}")
            print(f"Lämpötila:       {lampotila} °C")
            print("-----------------")

    except requests.exceptions.RequestException:
        print("Virhe yhteydessä OpenWeatherMap-palveluun.")
        print("Tarkista internet-yhteys ja että API-avain on oikein.")
    except KeyError:
        print("Virhe saaduissa tiedoissa (mahdollisesti väärä API-avain).")