"""Unit tests for programmer calculator."""

import unittest
from calculator import Calculator


class TestCalculatorParsing(unittest.TestCase):
    """Test number parsing from different bases."""
    
    def test_parse_decimal(self):
        """Test parsing decimal numbers."""
        self.assertEqual(Calculator.parse("42"), 42)
        self.assertEqual(Calculator.parse("255"), 255)
        self.assertEqual(Calculator.parse(42), 42)
    
    def test_parse_hex(self):
        """Test parsing hexadecimal numbers."""
        self.assertEqual(Calculator.parse("0xFF"), 255)
        self.assertEqual(Calculator.parse("0x10"), 16)
        self.assertEqual(Calculator.parse("0xa"), 10)
        self.assertEqual(Calculator.parse("0XFF"), 255)  # uppercase prefix
    
    def test_parse_binary(self):
        """Test parsing binary numbers."""
        self.assertEqual(Calculator.parse("0b1010"), 10)
        self.assertEqual(Calculator.parse("0b11111111"), 255)
        self.assertEqual(Calculator.parse("0B1010"), 10)  # uppercase prefix
    
    def test_parse_octal(self):
        """Test parsing octal numbers."""
        self.assertEqual(Calculator.parse("0o77"), 63)
        self.assertEqual(Calculator.parse("0o10"), 8)
        self.assertEqual(Calculator.parse("0O77"), 63)  # uppercase prefix
    
    def test_parse_negative(self):
        """Test parsing negative numbers."""
        self.assertEqual(Calculator.parse("-42"), -42)
        self.assertEqual(Calculator.parse("-0xFF"), -255)
    
    def test_parse_whitespace(self):
        """Test parsing with whitespace."""
        self.assertEqual(Calculator.parse("  42  "), 42)
        self.assertEqual(Calculator.parse("  0xFF  "), 255)
    
    def test_parse_invalid(self):
        """Test parsing invalid values."""
        with self.assertRaises(ValueError):
            Calculator.parse("invalid")
        with self.assertRaises(ValueError):
            Calculator.parse("0xGG")
        with self.assertRaises(ValueError):
            Calculator.parse([])


class TestArithmeticOperations(unittest.TestCase):
    """Test arithmetic operations."""
    
    def test_add_decimal(self):
        """Test addition with decimal numbers."""
        self.assertEqual(Calculator.add(10, 20), 30)
        self.assertEqual(Calculator.add("10", "20"), 30)
    
    def test_add_hex(self):
        """Test addition with hexadecimal numbers."""
        self.assertEqual(Calculator.add("0x10", "0x20"), 0x30)
        self.assertEqual(Calculator.add("0xFF", "0x01"), 256)
    
    def test_add_mixed_bases(self):
        """Test addition with mixed number bases."""
        self.assertEqual(Calculator.add("0b1010", "10"), 20)  # 10 + 10
        self.assertEqual(Calculator.add("0xFF", "1"), 256)
    
    def test_sub_decimal(self):
        """Test subtraction with decimal numbers."""
        self.assertEqual(Calculator.sub(20, 10), 10)
        self.assertEqual(Calculator.sub("100", "50"), 50)
    
    def test_sub_hex(self):
        """Test subtraction with hexadecimal numbers."""
        self.assertEqual(Calculator.sub("0x20", "0x10"), 0x10)
        self.assertEqual(Calculator.sub("0xFF", "0x01"), 254)
    
    def test_sub_negative_result(self):
        """Test subtraction resulting in negative number."""
        self.assertEqual(Calculator.sub(10, 20), -10)


class TestBitwiseOperations(unittest.TestCase):
    """Test bitwise operations."""
    
    def test_and(self):
        """Test bitwise AND."""
        self.assertEqual(Calculator.and_(0b1010, 0b1100), 0b1000)
        self.assertEqual(Calculator.and_("0xFF", "0x0F"), 0x0F)
        self.assertEqual(Calculator.and_(12, 10), 8)
    
    def test_or(self):
        """Test bitwise OR."""
        self.assertEqual(Calculator.or_(0b1010, 0b1100), 0b1110)
        self.assertEqual(Calculator.or_("0xF0", "0x0F"), 0xFF)
        self.assertEqual(Calculator.or_(12, 10), 14)
    
    def test_xor(self):
        """Test bitwise XOR."""
        self.assertEqual(Calculator.xor(0b1010, 0b1100), 0b0110)
        self.assertEqual(Calculator.xor("0xFF", "0xFF"), 0)
        self.assertEqual(Calculator.xor(12, 10), 6)
    
    def test_not(self):
        """Test bitwise NOT."""
        self.assertEqual(Calculator.not_(0), -1)
        self.assertEqual(Calculator.not_(1), -2)
        self.assertEqual(Calculator.not_(-1), 0)
        self.assertEqual(Calculator.not_("0xFF"), -256)


class TestShiftOperations(unittest.TestCase):
    """Test shift operations."""
    
    def test_shl(self):
        """Test left shift."""
        self.assertEqual(Calculator.shl(1, 0), 1)
        self.assertEqual(Calculator.shl(1, 1), 2)
        self.assertEqual(Calculator.shl(1, 8), 256)
        self.assertEqual(Calculator.shl("0b1010", "2"), 0b101000)
        self.assertEqual(Calculator.shl("0xFF", "4"), 0xFF0)
    
    def test_shr(self):
        """Test right shift."""
        self.assertEqual(Calculator.shr(8, 0), 8)
        self.assertEqual(Calculator.shr(8, 1), 4)
        self.assertEqual(Calculator.shr(8, 3), 1)
        self.assertEqual(Calculator.shr("0b1010", "1"), 0b101)
        self.assertEqual(Calculator.shr("0xFF", "4"), 0x0F)
    
    def test_shr_to_zero(self):
        """Test right shift to zero."""
        self.assertEqual(Calculator.shr(1, 10), 0)


class TestComplexExpressions(unittest.TestCase):
    """Test combinations of operations."""
    
    def test_hex_and_shift(self):
        """Test combining hex parsing with shifts."""
        # (0xFF << 4) should be 0xFF0
        result = Calculator.shl("0xFF", 4)
        self.assertEqual(result, 0xFF0)
    
    def test_binary_operations_chain(self):
        """Test chaining multiple operations."""
        # ((10 & 14) | 4) should be ((0b1010 & 0b1110) | 0b0100) = (0b1010 | 0b0100) = 0b1110 = 14
        result = Calculator.or_(Calculator.and_(10, 14), 4)
        self.assertEqual(result, 14)


if __name__ == "__main__":
    unittest.main()
