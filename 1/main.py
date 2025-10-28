from typing import List

class Product:
    def __init__(self, name, price, quantity) -> None:
        if price < 0: raise ValueError("price can not be set in negative")
        if quantity < 0: raise ValueError("quantity can not be set in negative")
        
        self.name = name
        self.price = price
        self.quantity =quantity
    
    def __str__(self) -> str:
        return f"Product Name: {self.name}, Price: {self.price}, Quantity: {self.quantity}"

    def __add__(self, other):
        if not isinstance(other, Product):
            return ValueError("param is not of Product type")
        if self.name.lower() != other.name.lower():
            return ValueError("can only add products of same name")

        total_qty = self.quantity + other.quantity
        if total_qty == 0:
            avg_price = 0.0
        else:
            avg_price = (self.price * self.quantity + other.price * other.quantity)/total_qty
        return Product(self.name, avg_price, total_qty)

    def __it__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price
        

class Inventory:
    def __init__(self) -> None:
        self._products: List[Product] = []
    
    def add_product(self, product: Product):
        if not isinstance(product, Product):
            return NotImplemented
        self._products.append(product)

    def __len__(self):
        return len(self._products)       

    def __getitem__(self, idx):
        if 0 <= idx <= len(self._products):
            raise IndexError("Out of Bounds") 
        return self._products[idx]

    def search_by_name(self, name: str):
        q = name.lower()
        return [p for p in self._products if q in p.name.lower()]
    
