from fastapi import FastAPI
from routes import cliente, provedores, pasteles, ingredientes, recetas, ventas
import uvicorn

app = FastAPI()

app.include_router(cliente.router)
app.include_router(provedores.router)
app.include_router(pasteles.router)
app.include_router(ingredientes.router)
app.include_router(recetas.router)
app.include_router(ventas.router)


