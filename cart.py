class CartManager:
    def __init__(self):
        self.basket = []

    def add_to_cart(self, item_row, qty):
        # Check if item already exists in basket to update quantity
        found = False
        for index, (it, q) in enumerate(self.basket):
            if it[0] == item_row[0]:
                self.basket[index] = (it, q + qty)
                found = True
                break
        
        if not found:
            self.basket.append((item_row, qty))
        print("Item added to cart.")

    def show_cart(self):
        print("--- YOUR CART ---")
        grand = 0
        for it, q in self.basket:
            base = it[2] * q
            gst = base * it[3] / 100
            final = base + gst
            grand += final
            print(f"{it[1]} x {q} = ₹{final:.2f}")
        print("-" * 30)
        print(f"Total Payable: ₹{grand:.2f}")
