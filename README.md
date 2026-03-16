# 🔐 Network Intrusion Detector — ML + Cybersecurity

Classificatore di attacchi di rete basato su Machine Learning, addestrato sul dataset KDD Cup 1999.
Progetto end-to-end: dall'analisi dei dati al deploy come API containerizzata.

## 🎯 Obiettivo
Costruire un modello capace di classificare il traffico di rete in:
- **Normal** — traffico legittimo
- **DoS** — Denial of Service
- **Probe** — scansione della rete
- **R2L** — accesso non autorizzato da remoto

## 📊 Risultati
| Modello | Accuracy | F1-Score |
|---|---|---|
| Binario (normale vs attacco) | 99.97% | 99.97% |
| Multiclasse (4 categorie) | 99.56% | 99.56% |

## 🛠️ Stack Tecnologico
- **Python 3.12** — linguaggio principale
- **Pandas + Scikit-learn** — analisi dati e ML
- **MLflow** — tracking degli esperimenti
- **FastAPI** — API REST per il deploy
- **Docker** — containerizzazione

## 🚀 Come avviare il progetto

### 1. Clona il repository
```bash
git clone https://github.com/TUO_USERNAME/cybersecurity-ml.git
cd cybersecurity-ml
```

### 2. Crea l'ambiente virtuale
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Scarica il dataset
```bash
export KAGGLE_API_TOKEN=il_tuo_token
kaggle datasets download -d galaxyh/kdd-cup-1999-data -p data/ --unzip
```

### 4. Avvia l'API
```bash
uvicorn src.predict:app --reload
# API disponibile su http://127.0.0.1:8000/docs
```

### 5. Oppure con Docker
```bash
docker build -t intrusion-detector .
docker run -p 8000:8000 intrusion-detector
```

## 📁 Struttura del progetto
```
cybersecurity-ml/
├── data/              ← dataset (non incluso, scarica con Kaggle)
├── notebooks/
│   └── 01_EDA.ipynb   ← EDA + training completo
├── src/
│   └── predict.py     ← API FastAPI
├── Dockerfile
└── requirements.txt
```

## 👩‍💻 Autore
Nives — percorso verso ML Engineer