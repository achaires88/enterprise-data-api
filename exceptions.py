class SalesOrderNotFoundError(Exception):
    def __init__(self, sales_order: str):
        self.sales_order = sales_order
        self.message = f"Sales order {sales_order} not found"

        super().__init__(self.message)