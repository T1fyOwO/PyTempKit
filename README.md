# PyTemp

**An Easy-to-use Python Library To Convert Temperatures.**

PyTemp is a lightweight Python library designed to make temperature conversions simple and convenient.

## Features

- Easy-to-use conversion functions.
- Supports four temperature units:
  - Celsius (°C)
  - Fahrenheit (°F)
  - Kelvin (K)
  - Rankine (°R)
- Case-insensitive unit inputs.
- Supports unit abbreviations and full names.

## Installation

```bash
pip install pytemp
```

*PyTemp is not yet published on PyPI.*

## Usage

```python
import pytemp

# Convert 100 Fahrenheit to Kelvin
result = pytemp.convert.fahrenheit(100, "K")

print(result)
```

## Available Conversion Functions

Each function converts FROM the unit specified by its name TO the unit provided in `Convert_To`.

- `pytemp.convert.celsius(Value, Convert_To)`
- `pytemp.convert.fahrenheit(Value, Convert_To)`
- `pytemp.convert.kelvin(Value, Convert_To)`
- `pytemp.convert.rankine(Value, Convert_To)`

## Supported Unit Inputs

Unit inputs are case-insensitive.

- Celsius: `C`, `c`, `Celsius`
- Fahrenheit: `F`, `f`, `Fahrenheit`
- Kelvin: `K`, `k`, `Kelvin`
- Rankine: `R`, `r`, `Rankine`

## Examples

```python
import pytemp

print(pytemp.convert.fahrenheit(100, "K"))
print(pytemp.convert.celsius(25, "F"))
print(pytemp.convert.kelvin(300, "R"))
print(pytemp.convert.rankine(100, "C"))
```

## License

PyTemp is licensed under the MIT License.
