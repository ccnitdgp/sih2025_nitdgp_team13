

## 🧑‍💻 Setup Instructions

```bash
# 1. Clone Repository
git clone https://github.com/yourusername/metromind.git
cd metromind

# 2. Backend Setup
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload

# 3. Frontend Setup
cd frontend
npm install
npm run dev
