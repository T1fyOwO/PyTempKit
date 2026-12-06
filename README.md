# PyTempKit

**An Easy-to-use Python Library To Convert Temperatures.**

PyTempKit is a lightweight Python library designed to make temperature conversions simple and convenient.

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
pip install pytempkit
```

*PyTempKit is published on PyPI at https://pypi.org/project/pytempkit.*

## Usage

```python
import pytempkit

# Convert 100 Fahrenheit to Kelvin
result = pytempkit.convert.fahrenheit(100, "K")

print(result)
```

## Available Conversion Functions

Each function converts FROM the unit specified by its name TO the unit provided in `Convert_To`.

- `pytempkit.convert.celsius(Value, Convert_To)`
- `pytempkit.convert.fahrenheit(Value, Convert_To)`
- `pytempkit.convert.kelvin(Value, Convert_To)`
- `pytempkit.convert.rankine(Value, Convert_To)`

## Supported Unit Inputs

Unit inputs are case-insensitive.

- Celsius: `C`, `c`, `Celsius`
- Fahrenheit: `F`, `f`, `Fahrenheit`
- Kelvin: `K`, `k`, `Kelvin`
- Rankine: `R`, `r`, `Rankine`

## Examples

```python
import pytempkit

print(pytempkit.convert.fahrenheit(100, "K"))
print(pytempkit.convert.celsius(25, "F"))
print(pytempkit.convert.kelvin(300, "R"))
print(pytempkit.convert.rankine(100, "C"))
```

## License

PyTempKit is licensed under the MIT License.
