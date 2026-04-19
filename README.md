# RepairHub Romania 🛠️

## Descriere
RepairHub Romania este o platformă PWA (Progressive Web App) pentru anunțuri de reparații casnice și construcții minore în România. Conectează persoanele care au nevoie de reparații cu meșterii locali.

## Funcționalități

### ✅ Autentificare
- Login cu Google (OAuth)
- Înregistrare cu Email/Parolă

### ✅ Anunțuri de Reparații
- Creare anunțuri "Caut meșter" sau "Ofer servicii"
- 13 categorii de reparații
- Geolocație GPS
- Filtrare după categorie, județ, oraș

### ✅ Asistent AI
- Sfaturi pentru reparații casnice
- Powered by OpenAI GPT-4o

### ✅ Chat & Mesagerie
- Comunicare directă între utilizatori
- Notificări pentru mesaje noi

### ✅ Rating & Recenzii
- Evaluări cu stele (1-5)
- Comentarii și feedback

### ✅ Notificări
- Push notifications în browser
- Alerte sonore pentru anunțuri noi
- Configurare zonă de interes

### ✅ PWA
- Instalabil pe telefon
- Funcționează offline
- Design responsive

## Tech Stack
- **Backend**: FastAPI (Python)
- **Frontend**: React + TailwindCSS
- **Database**: MongoDB
- **AI**: OpenAI GPT (via Emergent LLM Key)

## Categorii de Reparații
- ⚡ Instalații Electrice
- 🔧 Instalații Sanitare
- 🪚 Tâmplărie
- 🎨 Zugrăveli
- 🏠 Amenajări Interioare
- 🧱 Construcții Minore
- 📺 Reparații Electrocasnice
- 🪑 Mobilier
- ❄️ Încălzire / Climatizare
- 🏗️ Acoperiș
- 🪵 Pardoseli
- 🚪 Ferestre și Uși
- 🔨 Altele

## Instalare și Rulare

### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn server:app --reload --port 8001
```

### Frontend
```bash
cd frontend
yarn install
yarn start
```

## Variabile de Mediu

### Backend (.env)
```
MONGO_URL=mongodb://localhost:27017
DB_NAME=repairhub_db
EMERGENT_LLM_KEY=your-key-here
JWT_SECRET=your-secret
```

### Frontend (.env)
```
REACT_APP_BACKEND_URL=http://localhost:8001
```

## Disclaimer
RepairHub Romania nu își asumă responsabilitatea pentru calitatea lucrărilor efectuate sau plățile dintre părți.

## License
MIT
