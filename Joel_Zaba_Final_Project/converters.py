# Author: Joel Zaba
# CS-1410 Final Project
# UNiversal Unit Converter (UNUC)

from __future__ import annotations

from abc import ABC, abstractmethod
from enum import Enum, auto


class ConversionError(Exception):
    """Raised when a conversion cannot be performed."""
    pass


class ConversionCategory(Enum):
    LENGTH = auto()
    MASS = auto()
    VOLUME = auto()
    TEMPERATURE = auto()



# ABSTRACT STRATEGY BASE CLASS

class ConversionStrategy(ABC):

    @abstractmethod
    def convert(self, value: float, from_unit: str, to_unit: str) -> float:
        pass

    def _validate_value(self, value: float):
        if value < 0:
            raise ValueError("Value must be non-negative.")



# CONTEXT CLASS (USES STRATEGY)


class UnitConverter:
    def __init__(self, strategy: ConversionStrategy):
        self._strategy = strategy

    def set_strategy(self, strategy: ConversionStrategy):
        self._strategy = strategy

    def convert(self, value: float, from_unit: str, to_unit: str) -> float:
        return self._strategy.convert(value, from_unit, to_unit)


# LENGTH STRATEGY (supports 1D, 2D, 3D units)

class LengthConversionStrategy(ConversionStrategy):

    LENGTH_FACTORS_IN_METERS = {
        "m": 1.0,
        "km": 1000.0,
        "cm": 0.01,
        "mm": 0.001,
        "in": 0.0254,
        "ft": 0.3048,
        "yd": 0.9144,
        "mi": 1609.34,
    }

    def _parse_unit(self, unit: str) -> tuple[str, int]:
        """
        Parse unit like:
        - m, km, cm
        - cm2, cm3
        - cm^2, cm^3
        Returns: (base_unit, exponent)
        """
        u = unit.strip().lower().replace(" ", "")

        exponent = 1

        if "^" in u:
            base, e = u.split("^")
            exponent = int(e)
            u = base
        else:
            if u.endswith("2"):
                exponent = 2
                u = u[:-1]
            elif u.endswith("3"):
                exponent = 3
                u = u[:-1]

        if exponent not in (1, 2, 3):
            raise ValueError(f"Unsupported exponent in unit: {unit}")

        if u not in self.LENGTH_FACTORS_IN_METERS:
            raise ValueError(f"Unknown length unit: {unit}")

        return u, exponent

    def convert(self, value: float, from_unit: str, to_unit: str) -> float:
        self._validate_value(value)

        base_from, exp_from = self._parse_unit(from_unit)
        base_to, exp_to = self._parse_unit(to_unit)

        if exp_from != exp_to:
            raise ValueError("Cannot convert between dimensions (e.g. m2 → m3).")

        exponent = exp_from

        f_from = self.LENGTH_FACTORS_IN_METERS[base_from] ** exponent
        f_to = self.LENGTH_FACTORS_IN_METERS[base_to] ** exponent

        return (value * f_from) / f_to



# MASS STRATEGY


class MassConversionStrategy(ConversionStrategy):

    MASS_FACTORS_IN_GRAMS = {
        "g": 1.0,
        "kg": 1000.0,
        "oz": 28.3495,
        "lb": 453.592,
    }

    def convert(self, value: float, from_unit: str, to_unit: str):
        self._validate_value(value)

        f = from_unit.strip().lower()
        t = to_unit.strip().lower()

        if f not in self.MASS_FACTORS_IN_GRAMS:
            raise ValueError(f"Unknown mass unit: {from_unit}")
        if t not in self.MASS_FACTORS_IN_GRAMS:
            raise ValueError(f"Unknown mass unit: {to_unit}")

        value_grams = value * self.MASS_FACTORS_IN_GRAMS[f]
        return value_grams / self.MASS_FACTORS_IN_GRAMS[t]


# VOLUME STRATEGY (liquid volume)

class VolumeConversionStrategy(ConversionStrategy):

    VOLUME_FACTORS_IN_ML = {
        "ml": 1.0,
        "l": 1000.0,
        "fl_oz": 29.5735,
        "cup": 240.0,
        "pint": 473.176,
        "quart": 946.353,
        "gal": 3785.41,
    }

    def convert(self, value: float, from_unit: str, to_unit: str):
        self._validate_value(value)

        f = from_unit.strip().lower()
        t = to_unit.strip().lower()

        if f not in self.VOLUME_FACTORS_IN_ML:
            raise ValueError(f"Unknown volume unit: {from_unit}")
        if t not in self.VOLUME_FACTORS_IN_ML:
            raise ValueError(f"Unknown volume unit: {to_unit}")

        value_ml = value * self.VOLUME_FACTORS_IN_ML[f]
        return value_ml / self.VOLUME_FACTORS_IN_ML[t]
    

# TEMPERATURE STRATEGY (C, F, K conversions)


class TemperatureConversionStrategy(ConversionStrategy):

    def convert(self, value: float, from_unit: str, to_unit: str) -> float:
        self._validate_value_temperature(value)

        f = from_unit.strip().lower()
        t = to_unit.strip().lower()

        # Convert ANY temperature → Celsius first
        celsius = self._to_celsius(value, f)

        # Convert Celsius → target unit
        return self._from_celsius(celsius, t)

    def _validate_value_temperature(self, value):
        # Temperature is allowed to be negative (°C and °F), so do nothing.
        pass

    # Convert from ANY scale → CELSIUS
    
    def _to_celsius(self, value, unit):
        if unit == "c":
            return value
        elif unit == "f":
            return (value - 32) * 5/9
        elif unit == "k":
            return value - 273.15
        else:
            raise ValueError(f"Unknown temperature unit: {unit}")


    # Convert CELSIUS → ANY scale

    def _from_celsius(self, value, unit):
        if unit == "c":
            return value
        elif unit == "f":
            return value * 9/5 + 32
        elif unit == "k":
            return value + 273.15
        else:
            raise ValueError(f"Unknown temperature unit: {unit}")


# FACTORY PATERN

class ConverterFactory:

    @staticmethod
    def create_converter(category: ConversionCategory) -> UnitConverter:
        if category == ConversionCategory.LENGTH:
            return UnitConverter(LengthConversionStrategy())
        if category == ConversionCategory.MASS:
            return UnitConverter(MassConversionStrategy())
        if category == ConversionCategory.VOLUME:
            return UnitConverter(VolumeConversionStrategy())
        if category == ConversionCategory.TEMPERATURE:
            return UnitConverter(TemperatureConversionStrategy())
        raise ConversionError("Unsupported conversion category.")
