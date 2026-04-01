import requests


def hae_chuck_vitsi():
    """Hakee satunnaisen Chuck Norris -vitsin ja tulostaa vain vitsin tekstin."""
    url = "https://api.chucknorris.io/jokes/random"

    try:
        vastaus = requests.get(url)
        vastaus.raise_for_status()  

        data = vastaus.json()
        vitsi = data["value"]

        print(vitsi)

    except requests.exceptions.RequestException:
        print("Virhe vitin hakemisessa. Tarkista internet-yhteys.")


if __name__ == "__main__":  # ← TÄMÄ ON OIKEIN!
    print("Tässä satunnainen Chuck Norris -vitsi:\n")
    hae_chuck_vitsi()