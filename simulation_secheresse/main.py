from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class SimulationInput(BaseModel):
    duree: int
    humidite_initiale: float
    perte_eau_jour: float


@app.get("/")
def home():
    return {"message": "Simulation de sécheresse méditerranéenne"}


@app.post("/simulate")
def simulate(data: SimulationInput):

    humidite = data.humidite_initiale
    resultats = []

    for jour in range(data.duree + 1):

        resultats.append({
            "jour": jour,
            "humidite_sol": round(humidite, 2)
        })

        humidite = max(
            0,
            humidite - data.perte_eau_jour
        )

    return {"simulation": resultats}