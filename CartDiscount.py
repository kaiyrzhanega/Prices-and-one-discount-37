import pandas as pd
import json
import os


class CartDiscount:
    def __init__(self, csv_path, basket_path, discount=0.1):
        self.csv_path = csv_path
        self.basket_path = basket_path
        self.discount = 1 - discount

        self.df = None
        self.basket_ids = None

    def create_files_if_not_exist(self):
        # CSV жасау
        if not os.path.exists(self.csv_path):
            df = pd.DataFrame({
                "id": [1, 2, 3, 4],
                "price": [100, 200, 300, 400]
            })
            df.to_csv(self.csv_path, index=False)
            print("products.csv жасалды ✅")

        # JSON жасау
        if not os.path.exists(self.basket_path):
            with open(self.basket_path, "w") as f:
                json.dump([1, 3], f)
            print("basket.json жасалды ✅")

    def load_data(self):
        self.df = pd.read_csv(self.csv_path)

        with open(self.basket_path) as f:
            self.basket_ids = json.load(f)

        return self

    def apply_discount(self):
        self.df.loc[self.df["id"].isin(self.basket_ids), "price"] *= self.discount
        return self

    def save(self, output_path):
        self.df.to_csv(output_path, index=False)
        print("Сақталды:", output_path)


# ===== RUN =====
if __name__ == "__main__":
    base_path = r"C:\Users\Nuradin\PycharmProjects\PythonProject1"

    csv_path = os.path.join(base_path, "products.csv")
    basket_path = os.path.join(base_path, "basket.json")

    cart = CartDiscount(csv_path, basket_path)

    cart.create_files_if_not_exist()  # 🔥 автомат создание
    cart.load_data().apply_discount()

    print(cart.df)

    cart.save(os.path.join(base_path, "result.csv"))