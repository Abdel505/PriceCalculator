from CouponService import CouponService, InMemoryCouponService

# The Component Under Test (CUT)
class PriceCalculator:
    def __init__(self, coupon_service: CouponService):
        # Dependency Injection is used here to set the service
        self._coupon_service = coupon_service

    def get_user_coupon_code(self) -> str:
        code = input("Enter coupon code (or press Enter): ").strip().upper()
        return code

    def calculate_final_price(self, base_price: float, coupon_code: str) -> float:
        # The CUT asks its dependency (which is the stub) for the discount amount
        discount = self._coupon_service.get_discount_amount(coupon_code)
        final_price = base_price - discount
        return max(0, final_price)

# This block runs only when the script is executed directly
if __name__ == "__main__":
    # 1. Create an instance of the "real" service
    coupon_service = InMemoryCouponService()
    
    # 2. Create the PriceCalculator and inject the real service
    price_calculator = PriceCalculator(coupon_service=coupon_service)

    # 3. Use the calculator
    item_price = 100.00
    #coupon_code = "SAVE15"
    coupon_code = price_calculator.get_user_coupon_code()

    final_price = price_calculator.calculate_final_price(item_price, coupon_code)

    print(f"Original Price: ${item_price:.2f}")
    print(f"Coupon Code: '{coupon_code}'")
    print(f"Final Price: ${final_price:.2f}")