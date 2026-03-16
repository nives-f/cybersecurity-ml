from fastapi import FastAPI
from pydantic import BaseModel
import mlflow.sklearn
import pandas as pd

# Carica il modello da MLflow
model = mlflow.sklearn.load_model("notebooks/mlruns/2/models/m-9c67b381a2a0402cbf86cf5407a01dbd/artifacts")

# Definizione dell'app
app = FastAPI(title="Network Intrusion Detector", version="1.0")

# Schema dell'input
class Connection(BaseModel):
    duration: int
    protocol_type: int
    service: int
    flag: int
    src_bytes: int
    dst_bytes: int
    land: int
    wrong_fragment: int
    urgent: int
    hot: int
    num_failed_logins: int
    logged_in: int
    num_compromised: int
    root_shell: int
    su_attempted: int
    num_root: int
    num_file_creations: int
    num_shells: int
    num_access_files: int
    num_outbound_cmds: int
    is_host_login: int
    is_guest_login: int
    count: int
    srv_count: int
    serror_rate: float
    srv_serror_rate: float
    rerror_rate: float
    srv_rerror_rate: float
    same_srv_rate: float
    diff_srv_rate: float
    srv_diff_host_rate: float
    dst_host_count: int
    dst_host_srv_count: int
    dst_host_same_srv_rate: float
    dst_host_diff_srv_rate: float
    dst_host_same_src_port_rate: float
    dst_host_srv_diff_host_rate: float
    dst_host_serror_rate: float
    dst_host_srv_serror_rate: float
    dst_host_rerror_rate: float
    dst_host_srv_rerror_rate: float

@app.get("/")
def root():
    return {"message": "Network Intrusion Detector API 🔐"}

@app.post("/predict")
def predict(conn: Connection):
    data = pd.DataFrame([conn.dict()])
    prediction = model.predict(data)[0]
    return {
        "prediction": prediction,
        "description": {
            "normal": "Traffico normale",
            "dos": "Attacco DoS — Denial of Service",
            "probe": "Attacco Probe — scansione della rete",
            "r2l": "Attacco R2L — accesso non autorizzato da remoto"
        }.get(prediction, "Sconosciuto")
    }   