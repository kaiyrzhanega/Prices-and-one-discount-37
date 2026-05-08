from processor import PriceProcessor
import pandas as pd

class CartMerger(PriceProcessor):
    def get_merged_df(self, cart_ids):
        cart_df = pd.DataFrame({'id': cart_ids})
        return cart_df.merge(self.df, on='id', how='left')