"""Programmer calculator supporting multiple number bases and bitwise operations."""


class Calculator:
    """Programmer calculator with support for hex, binary, octal, and decimal numbers."""
    
    @staticmethod
    def parse(value):
        """
        Parse a number from various formats.
        
        Supports:
        - Hexadecimal: 0x prefix (e.g., 0xFF)
        - Binary: 0b prefix (e.g., 0b1010)
        - Octal: 0o prefix (e.g., 0o77)
        - Decimal: plain integer (e.g., 42)
        
        Args:
            value: String or integer to parse
            
        Returns:
            Integer value
            
        Raises:
            ValueError: If the value cannot be parsed
        """
        if isinstance(value, int):
            return value
        
        if isinstance(value, str):
            value = value.strip()
            try:
                # Python's int() handles 0x, 0b, 0o prefixes automatically with base 0
                return int(value, 0)
            except ValueError:
                raise ValueError(f"Cannot parse '{value}' as a number")
        
        raise ValueError(f"Unsupported type: {type(value)}")
    
    @staticmethod
    def add(a, b):
        """Add two numbers."""
        return Calculator.parse(a) + Calculator.parse(b)
    
    @staticmethod
    def sub(a, b):
        """Subtract b from a."""
        return Calculator.parse(a) - Calculator.parse(b)
    
    @staticmethod
    def and_(a, b):
        """Bitwise AND of two numbers."""
        return Calculator.parse(a) & Calculator.parse(b)
    
    @staticmethod
    def or_(a, b):
        """Bitwise OR of two numbers."""
        return Calculator.parse(a) | Calculator.parse(b)
    
    @staticmethod
    def xor(a, b):
        """Bitwise XOR of two numbers."""
        return Calculator.parse(a) ^ Calculator.parse(b)
    
    @staticmethod
    def not_(a):
        """Bitwise NOT of a number (returns two's complement)."""
        return ~Calculator.parse(a)
    
    @staticmethod
    def shl(a, shift):
        """Left shift a by shift bits."""
        return Calculator.parse(a) << Calculator.parse(shift)
    
    @staticmethod
    def shr(a, shift):
        """Right shift a by shift bits."""
        return Calculator.parse(a) >> Calculator.parse(shift)
