from datetime import datetime as dt

class BillManager:
    def __init__(self, db_object):
        self.con = db_object.conn
        self.cur = db_object.cursor

    def checkout(self, cart_list):
        if not cart_list:
            print("Cart is empty!")
            return

        print("--- FINAL INVOICE ---")
        now = dt.now()
        print(now.strftime("%d-%m-%Y %H:%M"))
        
        total_bill = 0
        
        for it, q in cart_list:
            base = it[2] * q
            gst_amt = base * it[3] / 100
            full_price = base + gst_amt
            total_bill += full_price

            print(f"{it[1]} | Qty: {q} | ₹{full_price:.2f}")

            # Save to database history
            sql = "INSERT INTO billhis(iname, price, gstrate, qty, gstam, total, tm) VALUES (%s,%s,%s,%s,%s,%s,%s)"
            data = (it[1], it[2], it[3], q, gst_amt, full_price, now)
            self.cur.execute(sql, data)
        
        self.con.commit()
        print("-" * 30)
        print(f"GRAND TOTAL: ₹{total_bill:.2f}")
        print("Thank you, come again!")

    def view_history(self):
        print("--- SALES HISTORY ---")
        self.cur.execute("SELECT * FROM billhis ORDER BY tm DESC")
        for r in self.cur.fetchall():
            print(f"{r[7]} | {r[1]} | Sold: ₹{r[6]}")
