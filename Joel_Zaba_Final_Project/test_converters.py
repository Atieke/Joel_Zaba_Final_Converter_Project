# Author: Joel Zaba
# CS-1410 Final Project
# UNiversal Unit Converter (UNUC)

"""
Unit tests for Universal Unit Converter.

Run with:
    python -m unittest test_converters.py
"""

import unittest

from converters import (
    ConverterFactory,
    ConversionCategory,
    LengthConversionStrategy,
    MassConversionStrategy,
    VolumeConversionStrategy,
    TemperatureConversionStrategy,
    UnitConverter
)


# ---------------------------------------------------------
# LENGTH TESTS
# ---------------------------------------------------------

class TestLengthConversions(unittest.TestCase):
    """Tests for 1D, 2D, 3D length-based conversions."""

    def setUp(self):
        self.converter = ConverterFactory.create_converter(ConversionCategory.LENGTH)

    def test_km_to_m(self):
        self.assertAlmostEqual(self.converter.convert(1.0, "km", "m"), 1000.0, places=5)

    def test_m_to_km(self):
        self.assertAlmostEqual(self.converter.convert(500.0, "m", "km"), 0.5, places=6)

    def test_cm2_to_m2(self):
        # 10,000 cm² = 1 m²
        result = self.converter.convert(10_000.0, "cm2", "m2")
        self.assertAlmostEqual(result, 1.0, places=6)

    def test_cm2_to_m2_caret_format(self):
        result = self.converter.convert(10_000.0, "cm^2", "m^2")
        self.assertAlmostEqual(result, 1.0, places=6)

    def test_m3_to_cm3(self):
        # 1 m³ = 1,000,000 cm³
        result = self.converter.convert(1.0, "m3", "cm3")
        self.assertAlmostEqual(result, 1_000_000.0, places=1)

    def test_m3_to_cm3_caret_format(self):
        result = self.converter.convert(1.0, "m^3", "cm^3")
        self.assertAlmostEqual(result, 1_000_000.0, places=1)

    def test_dimension_mismatch_raises(self):
        with self.assertRaises(ValueError):
            self.converter.convert(1.0, "m2", "m3")

    def test_negative_length_raises(self):
        with self.assertRaises(ValueError):
            self.converter.convert(-5.0, "m", "cm")

    def test_unknown_length_unit_raises(self):
        with self.assertRaises(ValueError):
            self.converter.convert(1.0, "meterz", "cm")


# ---------------------------------------------------------
# MASS TESTS
# ---------------------------------------------------------

class TestMassConversions(unittest.TestCase):

    def setUp(self):
        self.converter = ConverterFactory.create_converter(ConversionCategory.MASS)

    def test_kg_to_lb(self):
        result = self.converter.convert(1.0, "kg", "lb")
        self.assertAlmostEqual(result, 2.20462, places=3)

    def test_lb_to_kg(self):
        result = self.converter.convert(2.20462, "lb", "kg")
        self.assertAlmostEqual(result, 1.0, places=2)

    def test_unknown_mass_unit_raises(self):
        with self.assertRaises(ValueError):
            self.converter.convert(1.0, "stone", "kg")

    def test_negative_mass_raises(self):
        with self.assertRaises(ValueError):
            self.converter.convert(-1.0, "kg", "lb")


# ---------------------------------------------------------
# VOLUME TESTS
# ---------------------------------------------------------

class TestVolumeConversions(unittest.TestCase):

    def setUp(self):
        self.converter = ConverterFactory.create_converter(ConversionCategory.VOLUME)

    def test_l_to_gal(self):
        # 1 L ≈ 0.264172 gallons
        result = self.converter.convert(1.0, "l", "gal")
        self.assertAlmostEqual(result, 0.264172, places=3)

    def test_ml_to_cup(self):
        result = self.converter.convert(240.0, "ml", "cup")
        self.assertAlmostEqual(result, 1.0, places=3)

    def test_unknown_volume_unit_raises(self):
        with self.assertRaises(ValueError):
            self.converter.convert(1.0, "bucket", "l")

    def test_negative_volume_raises(self):
        with self.assertRaises(ValueError):
            self.converter.convert(-10.0, "ml", "l")


# ---------------------------------------------------------
# TEMPERATURE TESTS
# ---------------------------------------------------------

class TestTemperatureConversions(unittest.TestCase):

    def setUp(self):
        self.converter = ConverterFactory.create_converter(ConversionCategory.TEMPERATURE)

    def test_c_to_f(self):
        result = self.converter.convert(0.0, "C", "F")
        self.assertAlmostEqual(result, 32.0, places=3)

    def test_f_to_c(self):
        result = self.converter.convert(32.0, "F", "C")
        self.assertAlmostEqual(result, 0.0, places=3)

    def test_c_to_k(self):
        result = self.converter.convert(0.0, "C", "K")
        self.assertAlmostEqual(result, 273.15, places=3)

    def test_k_to_c(self):
        result = self.converter.convert(273.15, "K", "C")
        self.assertAlmostEqual(result, 0.0, places=3)

    def test_f_to_k(self):
        # 32°F = 273.15 K
        result = self.converter.convert(32.0, "F", "K")
        self.assertAlmostEqual(result, 273.15, places=3)

    def test_k_to_f(self):
        # 273.15 K = 32°F
        result = self.converter.convert(273.15, "K", "F")
        self.assertAlmostEqual(result, 32.0, places=3)

    def test_negative_temperature_allowed(self):
        # -40°C = -40°F
        result = self.converter.convert(-40.0, "C", "F")
        self.assertAlmostEqual(result, -40.0, places=3)

    def test_unknown_temperature_unit_raises(self):
        with self.assertRaises(ValueError):
            self.converter.convert(100.0, "X", "C")


# ---------------------------------------------------------
# POLYMORPHISM TEST
# ---------------------------------------------------------

class TestPolymorphism(unittest.TestCase):

    def test_strategy_switch(self):
        # Start with length
        converter = UnitConverter(LengthConversionStrategy())
        length_result = converter.convert(1.0, "km", "m")

        # Switch to mass
        converter.set_strategy(MassConversionStrategy())
        mass_result = converter.convert(1.0, "kg", "lb")

        self.assertNotEqual(length_result, mass_result)


if __name__ == "__main__":

    unittest.main()