"""Tests for the Number System Converter.

Run:  python test_converter.py
Every line prints PASS or FAIL. No extra tools needed.
"""

from converter import (convert, binary_to_gray, gray_to_binary,
                       decimal_to_bcd, bcd_to_decimal)

passed = failed = 0


def check(name, actual, expected):
    """Compare a real result with the expected one and record the outcome."""
    global passed, failed
    if actual == expected:
        passed += 1
        print(f"PASS  {name}")
    else:
        failed += 1
        print(f"FAIL  {name}: got {actual!r}, expected {expected!r}")


def check_error(name, func, *args):
    """The function must raise ValueError (a clean error, not a crash)."""
    global passed, failed
    try:
        func(*args)
    except ValueError:
        passed += 1
        print(f"PASS  {name} (rejected)")
    else:
        failed += 1
        print(f"FAIL  {name}: should have been rejected")


# standard systems  (base: bin=2, dec=10, oct=8, hex=16)
check("Dec 13 -> Bin", convert("13", 10, 2), "1101")
check("Dec 13 -> Oct", convert("13", 10, 8), "15")
check("Dec 13 -> Hex", convert("13", 10, 16), "D")
check("Bin 1101 -> Dec", convert("1101", 2, 10), "13")
check("Bin 1101 -> Oct", convert("1101", 2, 8), "15")
check("Bin 1101 -> Hex", convert("1101", 2, 16), "D")
check("Oct 15 -> Dec", convert("15", 8, 10), "13")
check("Oct 15 -> Bin", convert("15", 8, 2), "1101")
check("Hex D -> Dec", convert("D", 16, 10), "13")
check("Hex FF -> Bin", convert("FF", 16, 2), "11111111")
check("Hex ff lowercase", convert("ff", 16, 10), "255")
check("Zero", convert("0", 10, 2), "0")

# Gray
check("Bin 1101 -> Gray", binary_to_gray("1101"), "1011")
check("Gray 1011 -> Bin", gray_to_binary("1011"), "1101")
check("Gray round trip 101101", gray_to_binary(binary_to_gray("101101")), "101101")

# BCD
check("Dec 59 -> BCD", decimal_to_bcd("59"), "0101 1001")
check("BCD 0101 1001 -> Dec", bcd_to_decimal("0101 1001"), "59")
check("BCD without spaces", bcd_to_decimal("01011001"), "59")
check("Dec 0 -> BCD", decimal_to_bcd("0"), "0000")

# invalid input
check_error("Binary with digit 2", convert, "102", 2, 10, "Binary")
check_error("Octal with digit 8", convert, "18", 8, 10, "Octal")
check_error("Hex with letter G", convert, "1G", 16, 10, "Hexadecimal")
check_error("Decimal with letter", convert, "12A", 10, 2, "Decimal")
check_error("Empty input", convert, "", 10, 2)
check_error("Negative sign", convert, "-5", 10, 2)
check_error("Decimal point", convert, "1.5", 10, 2)
check_error("Gray with digit 2", binary_to_gray, "1021")
check_error("BCD invalid group 1010", bcd_to_decimal, "1010")
check_error("BCD length not multiple of 4", bcd_to_decimal, "10101")

print(f"\n{passed} passed, {failed} failed")
