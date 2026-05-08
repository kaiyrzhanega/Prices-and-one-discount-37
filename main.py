from calculator import CartCalculator
from checkout import Checkout
from visualizer import CartVisualizer

my_cart = [101, 103]

calc = CartCalculator()
before, after = calc.get_stats(my_cart)
print(f"До: {before}, После: {after}")

check = Checkout()
print(f"К оплате с НДС: {check.get_final_amount(my_cart, include_vat=True)}")

viz = CartVisualizer()
viz.save_bar_chart(my_cart)