# The CouponService interface that the PriceCalculator depends on (DOC)
class CouponService:
    def get_discount_amount(self, code: str) -> float:
        # In the real system, this would make a non-deterministic network call.
        raise NotImplementedError("Real service used network call")

# --- The Test Stub (Responder) ---
class FixedDiscountStub(CouponService):
    """
    A Test Stub that always returns a fixed discount of $10.00.
    This injects a predictable indirect input into the CUT.
    """
    def get_discount_amount(self, code: str) -> float:
        return 10.00

# --- A "Real" Service Implementation ---
class RealCouponService(CouponService):
    """
    A mock "real" implementation that might look up codes in a database.
    """
    def get_discount_amount(self, code: str) -> float:
        # In a real-world app, this might connect to a database or API.
        # For this example, we'll use a simple dictionary.
        coupon_database = {
            "SAVE15": 15.00,
            "BIGDISCOUNT": 20.00,
        }
        return coupon_database.get(code, 0.0) # Return 0.0 if coupon is not found
    
class InMemoryCouponService(CouponService):
    def __init__(self):
        self.coupons = {
            "WELCOME5": 5.00,
            "SUMMER10": 10.00,
            "VIP20": 20.00,
        }
    def get_discount_amount(self, code: str) -> float:
        if code in self.coupons:
            return self.coupons[code]
        return 0.0