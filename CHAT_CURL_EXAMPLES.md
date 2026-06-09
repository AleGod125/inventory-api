# Chat endpoint curl examples

Run the Flask backend first:

```powershell
.\.venv\Scripts\Activate.ps1
python app.py
```

Ask for total revenue:

```bash
curl -X POST http://127.0.0.1:5000/chat \
  -H "Content-Type: application/json" \
  -d "{\"message\":\"¿Cuál es el revenue total?\"}"
```

Ask for low stock products:

```bash
curl -X POST http://127.0.0.1:5000/chat \
  -H "Content-Type: application/json" \
  -d "{\"message\":\"¿Qué productos tienen bajo inventario?\"}"
```

Ask for the top revenue products:

```bash
curl -X POST http://127.0.0.1:5000/chat \
  -H "Content-Type: application/json" \
  -d "{\"message\":\"¿Cuáles son los productos con mayor revenue?\"}"
```
