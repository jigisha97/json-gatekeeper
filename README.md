# Flask JSON-Only POST API 🚀

This is a simple Flask project that exposes a **POST API** which accepts **only JSON** requests.

---

## 📂 Project Structure

```text
json-gatekeeper/
│
├── app.py             # Flask API server
├── requirements.txt   # Dependencies
└── README.md          # Documentation
```


## 🔧 Setup & Run

**Clone the repo**
```bash
git clone https://github.com/jigisha97/json-gatekeeper.git
cd json-gatekeeper
```

**Create & activate virtual environment (recommended)**
```bash
python3 -m venv venv
source venv/bin/activate     # Mac/Linux
venv\Scripts\activate        # Windows
```
**Install dependencies**
```bash
!pip install -r requirements.txt
```

## Run Flask API
**1. Open one terminal and start your Flask app:**
```bash
python app.py
```
Leave it running (don’t press Ctrl+C).

**2. Open a second terminal tab/window and run your curl command:**
```bash
curl -X POST http://127.0.0.1:5000/api/data \
     -H "Content-Type: application/json" \
     -d '{"name": "Jigisha", "role": "Data Scientist"}'
```

## Results:
**For JSON You should now see:**

{
  "message": "JSON received successfully!",
  "your_data": {
    "name": "Jigisha",
    "role": "Data Scientist"
  }
}

**3. Test with non-JSON**
```bash
curl -X POST http://127.0.0.1:5000/api/data \
     -H "Content-Type: text/plain" \
     -d "hello"
```
## Results:
**For Non JSON You should now see:**
{
  "error": "Invalid input. Only JSON is accepted."
}
