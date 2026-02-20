# Bollapalli Vishnavi Abhishikta

class DataSystems:
    def __init__(self):
        # 32-bit signed integer limits : FR2
        self.MIN_INT32 = -2147483648
        self.MAX_INT32 = 2147483647

    def process_input(self, decimal_input, format_selector):
        """
        Main logic to handle conversion, overflow, and saturation.
        """
        overflow = 0
        saturated = 0
        internal_value = decimal_input

        # FR4 & FR5: Overflow Detection and Saturation logic [cite: 61, 65]
        if decimal_input > self.MAX_INT32:
            internal_value = self.MAX_INT32
            overflow = 1
            saturated = 1
        elif decimal_input < self.MIN_INT32:
            internal_value = self.MIN_INT32
            overflow = 1
            saturated = 1

        # FR3: Convert to 32-bit Two's Complement binary string [cite: 57, 58]
        # Masking with 0xFFFFFFFF handles the Two's Complement for negative numbers
        binary_32 = format(internal_value & 0xFFFFFFFF, '032b')

        # FR6: Output Formatting [cite: 70, 71]
        value_out = ""
        if format_selector == "DEC":
            value_out = str(internal_value)
        elif format_selector == "BIN":
            value_out = binary_32
        elif format_selector == "HEX":
            value_out = format(internal_value & 0xFFFFFFFF, '08X')
        
        # FR7: Status Output [cite: 75, 76]
        return {
            "value_out": value_out,
            "overflow": overflow,
            "saturated": saturated
        }

# --- Section 2: Unit Tests 
def run_tests():
    pds = ProcessorDataSystem()
    test_cases = [
        (123, "DEC", "Positive Value"),
        (0, "BIN", "Zero"),
        (-123, "HEX", "Negative Value"),
        (2147483647, "DEC", "MAX_INT32"),
        (-2147483648, "DEC", "MIN_INT32"),
        (2147483648, "DEC", "Overflow (MAX+1)"),
        (-2147483649, "HEX", "Overflow (MIN-1)")
    ]

    print(f"{'Test Case':<20} | {'Input':<12} | {'Output':<10} | {'OV':<2} | {'SAT':<2}")
    print("-" * 55)
    for val, fmt, desc in test_cases:
        res = pds.process_input(val, fmt)
        print(f"{desc:<20} | {val:<12} | {res['value_out']:<10} | {res['overflow']:<2} | {res['saturated']:<2}")

if __name__ == "__main__":
    run_tests()
