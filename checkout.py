from merger import CartMerger
import numpy as np


class Checkout(CartMerger):
    def get_final_amount(self, cart_ids, include_vat=False):
        merged_df = self.get_merged_df(cart_ids)
        total = np.nansum(merged_df['price'].values) * 0.9

        if include_vat:
            total *= 1.12  # +12% НДС

        return round(total, 2)