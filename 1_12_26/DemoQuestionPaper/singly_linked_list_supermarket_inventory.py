class ProductNode:
    def __init__(self, product_id, name, quantity, price):
        self.product_id = product_id
        self.name = name
        self.quantity = quantity
        self.price = price
        self.next = None


class SupermarketInventory:
    def __init__(self):
        self.head = None

    # 1. Add a new product (at the end)
    def add_product(self, product_id, name, quantity, price):
        new_node = ProductNode(product_id, name, quantity, price)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    # 2. Search for a product using Product ID
    def search_product(self, product_id):
        curr = self.head
        while curr:
            if curr.product_id == product_id:
                return curr
            curr = curr.next
        return None

    # 3. Update product quantity
    def update_quantity(self, product_id, new_quantity):
        node = self.search_product(product_id)
        if node:
            node.quantity = new_quantity
            print(f"Updated {node.name} (ID: {product_id}) quantity to {new_quantity}.")
            return True
        print(f"Product ID {product_id} not found.")
        return False

    # 4. Delete a discontinued product by Product ID
    def delete_product(self, product_id):
        if not self.head:
            print("Inventory is empty.")
            return False

        if self.head.product_id == product_id:
            print(f"Deleted discontinued product: {self.head.name} (ID: {product_id}).")
            self.head = self.head.next
            return True

        prev = self.head
        curr = self.head.next
        while curr:
            if curr.product_id == product_id:
                print(f"Deleted discontinued product: {curr.name} (ID: {product_id}).")
                prev.next = curr.next
                return True
            prev = curr
            curr = curr.next

        print(f"Product ID {product_id} not found.")
        return False

    # 5. Display all products
    def display_all(self):
        if not self.head:
            print("No products in inventory.")
            return
        curr = self.head
        while curr:
            print(f"ID: {curr.product_id} | Name: {curr.name} | Qty: {curr.quantity} | Price: {curr.price}")
            curr = curr.next

    # 6. Find the product with the highest price
    def highest_priced_product(self):
        if not self.head:
            return None
        max_node = self.head
        curr = self.head.next
        while curr:
            if curr.price > max_node.price:
                max_node = curr
            curr = curr.next
        return max_node

    # 7. Display products whose quantity is below a specified limit
    def low_stock_products(self, limit):
        found = False
        curr = self.head
        while curr:
            if curr.quantity < limit:
                print(f"Low stock -> ID: {curr.product_id} | Name: {curr.name} | Qty: {curr.quantity}")
                found = True
            curr = curr.next
        if not found:
            print(f"No products with quantity below {limit}.")


# Example usage
inv = SupermarketInventory()
inv.add_product(101, "Rice (5kg)", 25, 320.0)
inv.add_product(102, "Milk (1L)", 8, 56.0)
inv.add_product(103, "Olive Oil", 15, 650.0)
inv.display_all()
inv.update_quantity(102, 4)
inv.low_stock_products(10)
top = inv.highest_priced_product()
if top:
    print(f"Highest priced: {top.name} ({top.price})")
inv.delete_product(103)