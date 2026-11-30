class Cashier:

    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        # Map product ID to its price for O(1) lookup
        self.price_map = {products[i]: prices[i] for i in range(len(products))}
        # Count of customers served so far
        self.customer_count = 0

    def getBill(self, product: List[int], amount: List[int]) -> float:
        # Increment the customer count
        self.customer_count += 1
        
        # Calculate the subtotal
        subtotal = 0.0
        for i in range(len(product)):
            subtotal += self.price_map[product[i]] * amount[i]
            
        # Check if this customer gets a discount
        if self.customer_count % self.n == 0:
            # Apply the discount
            subtotal = subtotal * ((100 - self.discount) / 100.0)
            
        return subtotal