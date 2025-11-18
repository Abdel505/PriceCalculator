import unittest
from unittest.mock import MagicMock, Mock
from PriceCalculator import PriceCalculator
from CouponService import FixedDiscountStub, InMemoryCouponService

# --- The Tests ---

class TestPriceCalculator(unittest.TestCase):
    def test_price_calling_test_stub(self):
        test_stub = FixedDiscountStub()
        mock_service = MagicMock(wraps=test_stub)
        calculator = PriceCalculator(coupon_service=mock_service)
        base_price = 30.00
        coupon = "ANYCODE"  # The specific code doesn't matter since the stub is hard-coded
        
        # Act: Call the CUT's method multiple times
        for _ in range(3):
            final_price = calculator.calculate_final_price(base_price, coupon)
            expected_price = base_price - test_stub.get_discount_amount(coupon)
            self.assertEqual(expected_price, final_price)

        # Spy Assertion: Verify the interaction
        # This will now FAIL because the method was called 3 times, not once.
        # mock_service.get_discount_amount.assert_called_once_with(coupon)
        self.assertEqual(3, mock_service.get_discount_amount.call_count)
                # --- Inspecting the Mock Object ---
        print("\n--- Introspection for test_price_calling_test_stub ---")
        print(f"Was the method called? (.called): {mock_service.get_discount_amount.called}")
        print(f"How many times was it called? (.call_count): {mock_service.get_discount_amount.call_count}")
        print(f"Arguments of the last call (.call_args): {mock_service.get_discount_amount.call_args}")
        print(f"List of all call arguments (.call_args_list): {mock_service.get_discount_amount.call_args_list}")
        print("----------------------------------------------------")


    def test_price_with_valid_coupon_discount(self):
        """
        Tests the final price calculation with a standard discount.
        """
        # Arrange (Setup)
        # 1. Create the Test Stub
        #test_stub = FixedDiscountStub()
        #mock_service = MagicMock(wraps=test_stub)
        #mock_service = MagicMock(test_stub)
        mock_service =Mock()
        mock_service.get_discount_amount.return_value = 10.00
        # 2. Inject and create the CUT
        calculator = PriceCalculator(coupon_service=mock_service)
        
        base_price = 50.00
        coupon = "001" # The specific code doesn't matter since the stub is hard-coded
        
        # Act (Exercise)
        final_price = calculator.calculate_final_price(base_price, coupon)
        
        # Assert (Verify)
        expected_price = 40.00  # $50.00 - $10.00 (from the stub)
        self.assertEqual(expected_price, final_price)
        #mock_service.get_discount_amount.assert_called_once_with(coupon)
        mock_service.get_discount_amount.assert_called_once_with("001")

        # --- Inspecting the Mock Object ---
        print("\n--- Mock Service Introspection ---")
        print(f"Was the method called? (.called): {mock_service.get_discount_amount.called}") 
        print(f"How many times was it called? (.call_count): {mock_service.get_discount_amount.call_count}")
        
        # .call_args shows the arguments of the *last* call
        print(f"Arguments of the last call (.call_args): {mock_service.get_discount_amount.call_args}")

        # .call_args_list shows the arguments for *all* calls
        print(f"List of all call arguments (.call_args_list): {mock_service.get_discount_amount.call_args_list}")
        print("------------------------------------")

    def test_price_with_fake_coupon_discount(self):
        fake_object = InMemoryCouponService()
        mockservice = Mock(wraps=fake_object)
        calculator = PriceCalculator(coupon_service=mockservice)
        base_price = 80.00
        for coupon in ["WELCOME5", "SUMMER10", "VIP20"]:
            
            final_price = calculator.calculate_final_price(base_price, coupon)
            expected_price = base_price - fake_object.get_discount_amount(coupon)
            self.assertEqual(expected_price, final_price)
            self.assertEqual(expected_price, final_price)
            print(f"Coupon: {coupon}, Final Price: ${final_price:.2f}")
            mockservice.get_discount_amount.assert_called_with(coupon)
        print("\n--- Mock Service Introspection Fake Discount---")
        print(f"Was the method called? (.called): {mockservice.get_discount_amount.called}") 
        print(f"How many times was it called? (.call_count): {mockservice.get_discount_amount.call_count}")
        print(f"List of all call arguments (.call_args_list): {mockservice.get_discount_amount.call_args_list}")
        print("------------------------------------")




    def test_price_does_not_go_below_zero_with_large_discount(self):
        """
        Tests that the final price is capped at zero if the discount
        is larger than the base price.
        """
        # Arrange
        discount_stub = FixedDiscountStub() # Returns $10.00
        calculator = PriceCalculator(coupon_service=discount_stub)
        base_price = 5.00 # Price is less than the discount
        
        # Act
        final_price = calculator.calculate_final_price(base_price, "BIGDISCOUNT")
        
        # Assert
        self.assertEqual(0.00, final_price)