from fastapi import FastAPI
app=FastAPI(title='MarsFiat')
@app.get('/api/health')
def h(): return {'status':'ok','node':'MarsFiat'}
