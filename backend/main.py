from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates
import sqlite3, os, json
app = FastAPI()
app.mount('/static', StaticFiles(directory='static'), name='static')
templates = Jinja2Templates(directory='templates')
DB='expenses.db'
def init_db():
    conn=sqlite3.connect(DB); c=conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY AUTOINCREMENT, amount REAL, category TEXT, note TEXT, created_at TEXT)''')
    conn.commit(); conn.close()
init_db()

@app.get('/', response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse('index.html', {'request': request})

@app.get('/api/expenses')
def list_expenses():
    conn=sqlite3.connect(DB); c=conn.cursor()
    c.execute('SELECT id,amount,category,note,created_at FROM expenses ORDER BY id DESC')
    rows=c.fetchall(); conn.close()
    return [{'id':r[0],'amount':r[1],'category':r[2],'note':r[3],'created_at':r[4]} for r in rows]

@app.post('/api/expenses')
async def add(request: Request):
    data = await request.json()
    amount=data.get('amount'); category=data.get('category'); note=data.get('note','')
    conn=sqlite3.connect(DB); c=conn.cursor()
    c.execute('INSERT INTO expenses (amount,category,note,created_at) VALUES (?,?,?,datetime("now"))', (amount,category,note))
    conn.commit(); id=c.lastrowid; conn.close()
    return {'id':id,'amount':amount,'category':category,'note':note}

if __name__=='__main__':
    import uvicorn; uvicorn.run('main:app', host='0.0.0.0', port=8002, reload=True)
