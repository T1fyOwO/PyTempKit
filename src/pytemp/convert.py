def _normalize_unit(unit):
    units = {
        "c": "celsius",
        "celsius": "celsius",
        "f": "fahrenheit",
        "fahrenheit": "fahrenheit",
        "k": "kelvin",
        "kelvin": "kelvin",
        "r": "rankine",
        "rankine": "rankine"
    }

    if not isinstance(unit, str):
        raise TypeError("Temperature unit must be a string.")

    unit = unit.strip().lower()

    if unit not in units:
        raise ValueError(f"Unsupported temperature unit: {unit}")

    return units[unit]


def _convert(value, from_unit, to_unit):
    from_unit = _normalize_unit(from_unit)
    to_unit = _normalize_unit(to_unit)

    # Convert every temperature to Kelvin first, giving us one common unit to work with.
    to_kelvin = {
        "celsius": lambda x: x + 273.15,
        "fahrenheit": lambda x: (x + 459.67) * 5 / 9,
        "kelvin": lambda x: x,
        "rankine": lambda x: x * 5 / 9
    }

    kelvin = to_kelvin[from_unit](value)

    # Convert from Kelvin to whichever unit the user requested.
    from_kelvin = {
        "celsius": lambda x: x - 273.15,
        "fahrenheit": lambda x: x * 9 / 5 - 459.67,
        "kelvin": lambda x: x,
        "rankine": lambda x: x * 9 / 5
    }

    return from_kelvin[to_unit](kelvin)


def celsius(Value, Convert_To):
    return _convert(Value, "celsius", Convert_To)


def fahrenheit(Value, Convert_To):
    return _convert(Value, "fahrenheit", Convert_To)


def kelvin(Value, Convert_To):
    return _convert(Value, "kelvin", Convert_To)


def rankine(Value, Convert_To):
    return _convert(Value, "rankine", Convert_To)


__all__ = [
    "celsius",
    "fahrenheit",
    "kelvin",
    "rankine"
]
