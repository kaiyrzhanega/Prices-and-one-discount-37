from processor import PriceProcessor
import numpy as np


class CartCalculator(PriceProcessor):
    def get_stats(self, cart_ids):
        mask = np.isin(self.ids, cart_ids)
        original_prices = self.df['price'].values[mask]

        total_before = np.sum(original_prices)
        total_after = np.sum(original_prices * 0.9)

        return total_before, total_after