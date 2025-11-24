class ItemManager:
    def __init__(self, db_object):
        self.con = db_object.conn
        self.cur = db_object.cursor

    def add_item(self):
        print("--- ADD NEW ITEM ---")
        n = input("Item Name: ")
        p = float(input("Price: "))
        g = float(input("GST %: "))
        
        sql = "INSERT INTO items (name, rate, gst) VALUES (%s, %s, %s)"
        self.cur.execute(sql, (n.title(), p, g))
        self.con.commit()
        print("Item Saved Successfully.")

    def list_items(self):
        print("--- ITEM LIST ---")
        self.cur.execute("SELECT * FROM items")
        rows = self.cur.fetchall()
        for r in rows:
            print(f"ID:{r[0]} | {r[1]} | Rs {r[2]} | GST:{r[3]}%")

    def delete_item(self):
        self.list_items()
        did = int(input("Enter ID to delete: "))
        self.cur.execute("DELETE FROM items WHERE id=%s", (did,))
        self.con.commit()
        print("Item Deleted.")

    def get_single_item(self, iid):
        self.cur.execute("SELECT * FROM items WHERE id=%s", (iid,))
        return self.cur.fetchone()

    # --- NEW FEATURE: UPDATE ITEM ---
    def update_item(self):
        self.list_items()
        uid = int(input("Enter ID to update: "))
        
        # Check if item exists first
        if not self.get_single_item(uid):
            print("Item ID not found!")
            return

        print("Leave blank if you don't want to change a value.")
        new_name = input("New Name (Enter to skip): ")
        new_price = input("New Price (Enter to skip): ")
        new_gst = input("New GST (Enter to skip): ")

        if new_name:
            self.cur.execute("UPDATE items SET name=%s WHERE id=%s", (new_name.title(), uid))
        if new_price:
            self.cur.execute("UPDATE items SET rate=%s WHERE id=%s", (float(new_price), uid))
        if new_gst:
            self.cur.execute("UPDATE items SET gst=%s WHERE id=%s", (float(new_gst), uid))
            
        self.con.commit()
        print("Item Updated Successfully.")
