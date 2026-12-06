
# PyTherm

**An Easy-to-use Python Library To Convert Temperatures.**

PyTherm is a lightweight Python library designed to make temperature conversions simple and convenient.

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
pip install pytherm
```

*PyTherm is not yet published on PyPI.*

## Usage

```python
import pytherm

# Convert 100 Fahrenheit to Kelvin
result = pytherm.convert.fahrenheit(100, "K")

print(result)
```

## Available Conversion Functions

Each function converts FROM the unit specified by its name TO the unit provided in `Convert_To`.

- `pytherm.convert.celsius(Value, Convert_To)`
- `pytherm.convert.fahrenheit(Value, Convert_To)`
- `pytherm.convert.kelvin(Value, Convert_To)`
- `pytherm.convert.rankine(Value, Convert_To)`

## Supported Unit Inputs

Unit inputs are case-insensitive.

- Celsius: `C`, `c`, `Celsius`
- Fahrenheit: `F`, `f`, `Fahrenheit`
- Kelvin: `K`, `k`, `Kelvin`
- Rankine: `R`, `r`, `Rankine`

## Examples

```python
import pytherm

print(pytherm.convert.fahrenheit(100, "K"))
print(pytherm.convert.celsius(25, "F"))
print(pytherm.convert.kelvin(300, "R"))
print(pytherm.convert.rankine(100, "C"))
```

## License

PyTherm is licensed under the MIT License.
