from fastapi import FastAPI, Body
from fastapi.staticfiles import StaticFiles
import pandas as pd
import numpy as np
import os

from visualizer import CartVisualizer

app = FastAPI()

if not os.path.exists('static'):
    os.makedirs('static')
app.mount("/static", StaticFiles(directory="static"), name="static")

viz = CartVisualizer('products.csv')


@app.post("/calculate")
async def calculate_cart(payload: dict = Body(...)):
    # Базаны оқу
    df_products = pd.read_csv('products.csv')
    ids_list = payload.get("ids", [])

    # Бағаларды есептеу
    prices = df_products[df_products['id'].isin(ids_list)]['price'].values
    t_before = float(np.sum(prices))
    t_after = float(t_before * 0.9)

    # 2. Графикті жасау және static папкасына сақтау
    chart_filename = "cart_chart.png"
    chart_path = f"static/{chart_filename}"
    viz.save_bar_chart(ids_list, filename=chart_path)

    # 3. Мәндерді және графикке сілтемені қайтару
    return {
        "total_before": round(t_before, 2),
        "total_after": round(t_after, 2),
        "chart_url": f"http://127.0.0.1:8000/{chart_path}"
    }