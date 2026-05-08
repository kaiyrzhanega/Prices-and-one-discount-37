from merger import CartMerger
import matplotlib.pyplot as plt
import numpy as np


class CartVisualizer(CartMerger):
    def save_bar_chart(self, cart_ids, filename='cart_plot.png'):
        df = self.get_merged_df(cart_ids).dropna()

        x = np.arange(len(df))
        width = 0.35

        plt.figure(figsize=(8, 5))
        plt.bar(x - width / 2, df['price'], width, label='До', color='skyblue')
        plt.bar(x + width / 2, df['price'] * 0.9, width, label='После', color='orange')

        plt.xticks(x, df['id'])
        plt.legend()
        plt.title("Сравнение цен в корзине")
        plt.savefig(filename)
        plt.close()
        return filename

