import pandas as pd
import numpy as np

class PriceProcessor:
    def __init__(self, csv_path='products.csv'):
        self.df = pd.read_csv(csv_path)
        self.prices = self.df['price'].values.astype(float)
        self.ids = self.df['id'].values

    def apply_vector_discount(self, target_ids):
        mask = np.isin(self.ids, target_ids)
        discounted = self.prices.copy()
        discounted[mask] *= 0.9
        return discounted