# rodar requirements.txt

# ativar venv
# source .venv/bin/activate

# # instalar a partir do requirements.txt
# pip install -r requirements.txt

#!/usr/bin/env python3
# Requer: pip install requests xmltodict

import requests
import xmltodict
from datetime import datetime

URL = "http://api.irishrail.ie/realtime/realtime.asmx/getCurrentTrainsXML_WithTrainType?TrainType=D"

def fetch_dart_trains():
    resp = requests.get(URL, timeout=10)
    resp.raise_for_status()
    # XML -> OrderedDict
    data = xmltodict.parse(resp.text)
    # Navega até a lista de objTrainPositions (estrutura conforme docs)
    # A estrutura pode variar; tratamos casos de 1 ou vários elementos
    root = data.get('ArrayOfObjTrainPositions', {})
    items = root.get('objTrainPositions', [])
    if isinstance(items, dict):
        items = [items]
    trains = []
    for t in items:
        trains.append({
            "code": t.get("TrainCode"),
            "status": t.get("TrainStatus"),
            "lat": t.get("TrainLatitude"),
            "lon": t.get("TrainLongitude"),
            "message": t.get("PublicMessage"),
            "direction": t.get("Direction"),
            "date": t.get("TrainDate")
        })
    return trains

def main():
    try:
        trains = fetch_dart_trains()
        print(f"Fetched {len(trains)} DART services at {datetime.utcnow().isoformat()}Z\n")
        for tr in trains:
            print(f"{tr['code']} | {tr['status']} | {tr['lat']},{tr['lon']} | {tr['direction']}")
            if tr['message']:
                print(f"  Message: {tr['message']}")
    except Exception as e:
        print("Erro ao buscar dados:", e)

if __name__ == "__main__":
    main()
