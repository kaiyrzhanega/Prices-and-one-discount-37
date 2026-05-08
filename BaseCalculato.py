import pandas as pd
import numpy as np
import json
import os


# 🔹 Базовый класс
class ProductDataset:
    def __init__(self, path):
        if not os.path.exists(path):
            raise FileNotFoundError(f"Файл табылмады: {path}")
        self.df = pd.read_csv(path)

    def get_prices(self, ids):
        filtered = self.df[self.df['id'].isin(ids)]
        return filtered['price'].values


# 🔹 Наследник (скидка)
class DiscountCalculator(ProductDataset):
    def __init__(self, path, discount=0.1):
        super().__init__(path)
        self.discount = discount

    def calculate_total(self, cart_ids):
        prices = self.get_prices(cart_ids)

        prices_np = np.array(prices)

        total_before = np.sum(prices_np)
        total_after = np.sum(prices_np * (1 - self.discount))

        return total_before, total_after


# 🔹 JSON оқу функциясы
def load_cart(json_path):
    if not os.path.exists(json_path):
        raise FileNotFoundError(f"JSON файл табылмады: {json_path}")

    with open(json_path, "r") as f:
        return json.load(f)


# 🔹 MAIN
if __name__ == "__main__":
    try:
        products_file = "products.csv"
        cart_file = "cart.json"

        cart_ids = load_cart(cart_file)

        calc = DiscountCalculator(products_file)

        before, after = calc.calculate_total(cart_ids)

        print("До скидки:", before)
        print("После скидки:", after)

    except Exception as e:
        print("Қате:", e)