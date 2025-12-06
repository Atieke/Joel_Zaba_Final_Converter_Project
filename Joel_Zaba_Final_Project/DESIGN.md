Project Title: Universal Unit Converter
Author: Joel Zaba
Course: CS-1410 Final Project
Date: December 2025

1. Overview

The Universal Unit Converter is a Python program built using object-oriented programming (OOP) and the Strategy and Factory design patterns.
Its purpose is to convert values across multiple categories: Length, Mass, Volume, and Temperature.
The program runs in the terminal through main.py and supports both metric and imperial units, including squared and cubed measurements.

2. Architecture and Class Relationships
2.1 Strategy Pattern

Each conversion category has its own strategy class:
_LengthConversionStrategy
_MassConversionStrategy
_VolumeConversionStrategy
_TemperatureConversionStrategy

All strategies implement a shared interface through a convert(value, unit_from, unit_to) method.
This makes it easy to add new categories later and allows the program to use polymorphism:
the UnitConverter works with any strategy interchangeably.

2.2 UnitConverter

The UnitConverter class stores the current strategy and delegates the conversion to it.
It allows switching strategies at runtime using set_strategy().
This keeps conversion logic separate from user interaction.

2.3 Factory Pattern

ConverterFactory creates the correct strategy object based on the user’s menu choice.
This avoids large if-else statements and keeps the main program clean and scalable.

3. File Responsibilities
converters.py
Contains all OOP logic, including:
_Strategy classes
_UnitConverter
_ConverterFactory
_Conversion formulas
_Input validation and error checking

This file is the core engine of the project.
main.py

Handles:
_User menu
_Input (value and units)
_Calling the appropriate converter
_Displaying results or errors
_test_converters.py

Includes automated tests using Python’s unittest framework.
Tests cover:
_correct calculations
_temperature formulas
_squared and cubed units
_factory behavior
_invalid inputs (unknown units, negative values)

Running the test suite confirms the program’s reliability.

4. Error Handling

_The system prevents invalid input through:
_Rejecting negative values for physical units (except temperature)
_Raising errors for unknown units
_Returning clear error messages from the UI
_Temperature allows negative values, but other conversions do not.

5. Design Decisions

I chose the Strategy Pattern to keep each conversion type in its own class, making the code modular and easy to extend.
The Factory Pattern prevents clutter in main.py and simplifies how strategies are created.
Polymorphism ensures that UnitConverter doesn’t need to know which specific strategy it is using, only that it can call .convert().

6. Reflection

This project helped me strengthen my understanding of OOP principles, design patterns, and clean architecture.
I also learned how automated testing improves program correctness and how to structure code across multiple files using a professional approach.