# Universal Unit Converter  
**Author:** Joel Zaba  
**Course:** CS-1410 – Final Project  
**Date:** December 2025  

---

## Overview  
This project is a **universal unit converter** built in Python using **object-oriented programming**, the **Strategy design pattern**, and basic error handling.  
It supports converting units across multiple measurement categories, including:

- **Length** (1D, 2D, 3D units → e.g., km, m, cm², cm³, ft, mile)  
- **Mass** (kg, g, lb, oz)  
- **Volume** (liters, milliliters, gallons)  
- **Temperature** (Celsius, Fahrenheit, Kelvin)

The program is interactive and runs from the terminal through `main.py`.

---

## Project Structure  

Although GitHub sorts files alphabetically, the project is organized as follows:

main.py # Program entry point – handles user interface
converters.py # All OOP logic: strategies, factory, and converter
test_converters.py # Automated unit tests using unittest
README.md # Overview, setup instructions, usage
DESIGN.md # System architecture & design decisions


---

## Features  
### ✔ Object-Oriented Design  
- Each conversion type uses its own **Strategy class**  
- The program chooses the correct calculation dynamically  
- Uses **polymorphism**, **encapsulation**, and a **Factory pattern**

### User-Friendly Interface  
- Simple menu  
- Clear prompts  
- Error messages for invalid units or negative inputs  
- Works with squared (`cm2`) and cubed (`m3`) units

### Automated Testing  
- 26+ tests covering  
  - all converters  
  - edge cases  
  - temperature  
  - error handling  
  - factory creation  
  - polymorphic switching

---

## How to Run the Program  

Make sure you are in the same folder as `main.py`, then run:

python main.py

Follow the on-screen menu to choose between:
Length
Mass
Volume
Temperature
Then enter a value, source unit, and target unit.

---

### Running the Tests

To run all automated tests:
python -m unittest test_converters.py

If everything is correct, you should see:
Ran 26 tests in 0.00X s
OK

---

### Example Conversions

Length
10 km → 10000 m  
1 m³ → 1000000 cm³  

Mass
1 kg → 2.20462 lb

Volume
1 L → 0.264172 gal

Temperature
0 °C → 32 °F  
273.15 K → 0 °C  

---

## Requirements

Python 3.10+
No external libraries required
Runs on Windows, macOS, and Linux

---

## Additional Files

This repository also contains:
DESIGN.md – explains architecture, UML, design patterns, and what was learned.