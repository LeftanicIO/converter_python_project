"""Number System Converter

Binary / Decimal / Octal / Hexadecimal, Gray Code, BCD 8421.

Run:
    python converter.py            graphical window (default)
    python converter.py --console  console menu
    python test_converter.py       run the tests

Python 3.8+. Standard library only.
"""

import sys
import tkinter as tk
from tkinter import ttk

DIGITS = "0123456789ABCDEF"

# Menu key -> (system name , base ) 
SYSTEMS = {
    "1": ("Binary", 2),
    "2": ("Decimal", 10),
    "3": ("Octal", 8),
    "4": ("Hexadecimal", 16),
}

MENU = """
========================================
        NUMBER SYSTEM CONVERTER
========================================
1) Binary / Decimal / Octal / Hexadecimal
2) Binary -> Gray Code
3) Gray Code -> Binary
4) Decimal -> BCD 8421
5) BCD 8421 -> Decimal
0) Exit
"""

SYSTEM_NAMES = [name for name, _ in SYSTEMS.values()]
BASE_BY_NAME = {name: base for name, base in SYSTEMS.values()}

# (label, mode key, fixed input system)
GUI_MODES = (
    ("Standard conversion", "standard", ""),
    ("Binary -> Gray Code", "bin_to_gray", "Binary"),
    ("Gray Code -> Binary", "gray_to_bin", "Gray Code"),
    ("Decimal -> BCD 8421", "dec_to_bcd", "Decimal"),
    ("BCD 8421 -> Decimal", "bcd_to_dec", "BCD 8421"),
)


# ---------------------------------------------------------------- validation
def clean(text):
    """Remove all spaces, make the text uppercase, and reject empty input."""
    text = "".join(text.split()).upper()
    if text == "":
        raise ValueError("Input is empty. Please type a value.")
    return text


def validate(text, base, name):
    """Check that every character is a valid digit of the chosen system."""
    text = clean(text)
    allowed = DIGITS[:base]
    for ch in text:
        if ch not in allowed:
            raise ValueError(
                f"'{ch}' is not a valid {name} digit. "
                f"Allowed digits: {' '.join(allowed)}"
            )
    return text


# -------------------------------------------- Binary / Decimal / Octal / Hex
def to_decimal(text, base, name="this system"):
    """Convert any standard system to a decimal integer.

    Manual method: start at 0 and do value * base + digit for each digit.
    """
    text = validate(text, base, name)
    value = 0
    for ch in text:
        value = value * base + DIGITS.index(ch)
    return value


def from_decimal(number, base):
    """Convert a decimal integer to any standard system.

    Manual method: divide by the base repeatedly, collect the remainders,
    then read them from last to first.
    """
    if number == 0:
        return "0"
    result = ""
    while number > 0:
        result = DIGITS[number % base] + result
        number //= base
    return result


def convert(text, src_base, dst_base, src_name="this system"):
    """Convert between any two standard systems (always through decimal)."""
    return from_decimal(to_decimal(text, src_base, src_name), dst_base)


# ---------------------------------------------------------------- Gray Code
def binary_to_gray(binary):
    """Convert Binary to Gray Code.

    The first bit stays the same. Every next bit is the XOR of the
    previous binary bit and the current binary bit.
    """
    b = validate(binary, 2, "Binary")
    gray = b[0]
    for i in range(1, len(b)):
        gray += str(int(b[i - 1]) ^ int(b[i]))
    return gray


def gray_to_binary(gray):
    """Convert Gray Code back to Binary.

    The first bit stays the same. Every next binary bit is the XOR of the
    previous binary result bit and the current Gray bit.
    """
    g = validate(gray, 2, "Gray Code")
    binary = g[0]
    for i in range(1, len(g)):
        binary += str(int(binary[i - 1]) ^ int(g[i]))
    return binary


# ---------------------------------------------------------------- BCD 8421
def decimal_to_bcd(decimal):
    """Convert Decimal to BCD 8421 with one 4-bit group per digit.

    Example: 59 -> 0101 1001.
    """
    d = validate(decimal, 10, "Decimal")
    groups = []
    for ch in d:
        digit = int(ch)
        bits = ""
        for _ in range(4):
            bits = str(digit % 2) + bits
            digit //= 2
        groups.append(bits)
    return " ".join(groups)


def bcd_to_decimal(bcd):
    """Convert BCD 8421 back to Decimal.

    Spaces are ignored. The length must be a multiple of 4, and every
    group must be 0000 to 1001 (0 to 9).
    """
    b = validate(bcd, 2, "BCD")
    if len(b) % 4 != 0:
        raise ValueError("BCD length must be a multiple of 4 bits.")
    result = ""
    for i in range(0, len(b), 4):
        group = b[i:i + 4]
        digit = 0
        for bit in group:
            digit = digit * 2 + int(bit)
        if digit > 9:
            raise ValueError(
                f"'{group}' is not a valid BCD group (max is 1001 = 9)."
            )
        result += str(digit)
    return result


# --------------------------------------------------------- console interface
def ask_system(prompt):
    """Ask for one standard system and return its (name, base)."""
    choice = input(f"{prompt} (1-4): ").strip()
    if choice not in SYSTEMS:
        raise ValueError("Invalid choice. Please type 1, 2, 3 or 4.")
    return SYSTEMS[choice]


def standard_conversion():
    """Ask for the two systems and a value, then show the result and steps."""
    print("\n--- Standard conversion ---")
    print("  1) Binary   2) Decimal   3) Octal   4) Hexadecimal")
    src_name, src_base = ask_system("Convert FROM")
    dst_name, dst_base = ask_system("Convert TO")
    value = input(f"\nEnter the {src_name} value: ")
    number = to_decimal(value, src_base, src_name)
    result = from_decimal(number, dst_base)
    print(f"\n  {clean(value)} ({src_name})  =  {result} ({dst_name})")
    print(f"  Steps: {src_name} -> Decimal ({number}) -> {dst_name}")


def main():
    """Show the menu and repeat until the user chooses Exit."""
    while True:
        print(MENU)
        choice = input("Your choice: ").strip()
        if choice == "0":
            print("Goodbye.")
            break
        try:
            if choice == "1":
                standard_conversion()
            elif choice == "2":
                value = input("Enter a Binary value: ")
                print(f"\n  Binary {clean(value)}  ->  Gray {binary_to_gray(value)}")
            elif choice == "3":
                value = input("Enter a Gray Code value: ")
                print(f"\n  Gray {clean(value)}  ->  Binary {gray_to_binary(value)}")
            elif choice == "4":
                value = input("Enter a Decimal value: ")
                print(f"\n  Decimal {clean(value)}  ->  BCD {decimal_to_bcd(value)}")
            elif choice == "5":
                value = input("Enter a BCD value (e.g. 0101 1001): ")
                print(f"\n  BCD {value.strip()}  ->  Decimal {bcd_to_decimal(value)}")
            else:
                print("Error: please choose a number from the menu.")
        except ValueError as error:
            print("Error:", error)
        print()


# ------------------------------------------------------------ graphical interface
def gui_convert(mode, value, src="", dst=""):
    """Return (result, note) for one GUI conversion.

    mode is a key from GUI_MODES. Raises ValueError for invalid input.
    """
    if mode == "standard":
        number = to_decimal(value, BASE_BY_NAME[src], src)
        result = from_decimal(number, BASE_BY_NAME[dst])
        return (
            f"{clean(value)} ({src})  =  {result} ({dst})",
            f"Steps: {src} -> Decimal ({number}) -> {dst}",
        )
    if mode == "bin_to_gray":
        return (
            f"Binary {clean(value)}  =  Gray {binary_to_gray(value)}",
            "First bit unchanged; each next bit is the XOR of two binary bits.",
        )
    if mode == "gray_to_bin":
        return (
            f"Gray {clean(value)}  =  Binary {gray_to_binary(value)}",
            "First bit unchanged; each next bit is the XOR of the bits before it.",
        )
    if mode == "dec_to_bcd":
        return (
            f"Decimal {clean(value)}  =  BCD {decimal_to_bcd(value)}",
            "Each decimal digit becomes its own 4-bit group.",
        )
    return (
        f"BCD {value.strip()}  =  Decimal {bcd_to_decimal(value)}",
        "Each 4-bit group must be 0000 to 1001 (0 to 9).",
    )


def build_gui(root):
    """Build the widgets of the graphical window."""
    root.title("Number System Converter")
    root.geometry("620x430")
    root.resizable(False, False)
    root.option_add("*Font", ("Segoe UI", 10))

    style = ttk.Style(root)
    style.configure("Title.TLabel", font=("Segoe UI", 18, "bold"))
    style.configure("Hint.TLabel", font=("Segoe UI", 9), foreground="#666666")
    style.configure("Result.TLabel", font=("Segoe UI", 11, "bold"),
                    foreground="#0b5d3b")
    style.configure("Note.TLabel", font=("Segoe UI", 9), foreground="#555555")
    style.configure("Error.TLabel", font=("Segoe UI", 10), foreground="#b00020")

    frame = ttk.Frame(root, padding=22)
    frame.grid(row=0, column=0, sticky="nsew")
    root.columnconfigure(0, weight=1)
    frame.columnconfigure(0, weight=1)

    ttk.Label(frame, text="Number System Converter",
              style="Title.TLabel").grid(row=0, column=0, sticky="w")
    ttk.Label(
        frame,
        text="Binary · Decimal · Octal · Hexadecimal · Gray Code · BCD 8421",
        style="Hint.TLabel",
    ).grid(row=1, column=0, sticky="w", pady=(2, 12))
    ttk.Separator(frame).grid(row=2, column=0, sticky="ew", pady=(0, 16))

    mode_row = ttk.Frame(frame)
    mode_row.grid(row=3, column=0, sticky="ew", pady=(0, 10))
    mode_row.columnconfigure(1, weight=1)
    ttk.Label(mode_row, text="Conversion:").grid(row=0, column=0,
                                                 sticky="w", padx=(0, 10))
    mode_box = ttk.Combobox(mode_row, values=[m[0] for m in GUI_MODES],
                            state="readonly")
    mode_box.current(0)
    mode_box.grid(row=0, column=1, sticky="ew")

    systems = ttk.Frame(frame)
    systems.grid(row=4, column=0, sticky="ew", pady=(0, 10))
    systems.columnconfigure(1, weight=1)
    systems.columnconfigure(3, weight=1)
    ttk.Label(systems, text="From:").grid(row=0, column=0, sticky="w",
                                          padx=(0, 8))
    src_box = ttk.Combobox(systems, values=SYSTEM_NAMES, state="readonly")
    src_box.current(1)
    src_box.grid(row=0, column=1, sticky="ew", padx=(0, 18))
    ttk.Label(systems, text="To:").grid(row=0, column=2, sticky="w",
                                        padx=(0, 8))
    dst_box = ttk.Combobox(systems, values=SYSTEM_NAMES, state="readonly")
    dst_box.current(3)
    dst_box.grid(row=0, column=3, sticky="ew")

    value_row = ttk.Frame(frame)
    value_row.grid(row=5, column=0, sticky="ew", pady=(0, 14))
    value_row.columnconfigure(1, weight=1)
    value_label = ttk.Label(value_row, text="Value:")
    value_label.grid(row=0, column=0, sticky="w", padx=(0, 10))
    value_var = tk.StringVar()
    value_entry = ttk.Entry(value_row, textvariable=value_var)
    value_entry.grid(row=0, column=1, sticky="ew")

    result_var = tk.StringVar()
    note_var = tk.StringVar()
    error_var = tk.StringVar()
    ttk.Label(frame, textvariable=result_var, style="Result.TLabel",
              wraplength=520, justify="left").grid(row=7, column=0, sticky="w")
    ttk.Label(frame, textvariable=note_var, style="Note.TLabel",
              wraplength=520, justify="left").grid(row=8, column=0,
                                                   sticky="w", pady=(4, 6))
    ttk.Label(frame, textvariable=error_var, style="Error.TLabel",
              wraplength=520, justify="left").grid(row=9, column=0, sticky="w")

    def set_output(result="", note="", error=""):
        """Replace the result, note, and error lines."""
        result_var.set(result)
        note_var.set(note)
        error_var.set(error)

    def on_mode_change(event=None):
        """Show the From/To row only for standard conversions."""
        _, mode, system = GUI_MODES[mode_box.current()]
        if mode == "standard":
            systems.grid()
            value_label.config(text="Value:")
        else:
            systems.grid_remove()
            value_label.config(text=f"{system} value:")
        set_output()
        value_entry.focus_set()

    def do_convert(event=None):
        """Run the selected conversion and show the result or the error."""
        _, mode, _ = GUI_MODES[mode_box.current()]
        try:
            result, note = gui_convert(mode, value_var.get(),
                                       src_box.get(), dst_box.get())
            set_output(result, note)
        except ValueError as error:
            set_output(error=f"Error: {error}")

    def clear():
        """Clear the input and the output."""
        value_var.set("")
        set_output()
        value_entry.focus_set()

    buttons = ttk.Frame(frame)
    buttons.grid(row=6, column=0, sticky="w", pady=(0, 16))
    ttk.Button(buttons, text="Convert", command=do_convert).grid(
        row=0, column=0, padx=(0, 8))
    ttk.Button(buttons, text="Clear", command=clear).grid(row=0, column=1)

    mode_box.bind("<<ComboboxSelected>>", on_mode_change)
    value_entry.bind("<Return>", do_convert)
    value_entry.focus_set()


def run_gui():
    """Open the graphical window."""
    root = tk.Tk()
    build_gui(root)
    root.mainloop()


if __name__ == "__main__":
    if "--console" in sys.argv:
        main()
    else:
        run_gui()
