# Package Sorter

A Python function for robotic automation systems that sorts packages into handling stacks based on their physical dimensions and mass.

## Usage

```python
from package_sorter import sort

# Sort a package by dimensions (cm) and mass (kg)
result = sort(width=100, height=50, length=75, mass=15)
print(result)  # Returns: "STANDARD", "SPECIAL", or "REJECTED"
```

## Sorting Rules

Packages are classified as:

- **Bulky**: Volume ≥ 1,000,000 cm³ OR any dimension ≥ 150 cm
- **Heavy**: Mass ≥ 20 kg

### Stack Categories

- **STANDARD**: Neither bulky nor heavy
- **SPECIAL**: Either bulky OR heavy (but not both)
- **REJECTED**: Both bulky AND heavy

## Examples

```python
# Standard package
sort(50, 50, 50, 10)      # → "STANDARD"

# Special package (bulky by dimension)
sort(150, 50, 50, 15)     # → "SPECIAL"

# Special package (heavy)
sort(80, 80, 80, 25)      # → "SPECIAL"

# Rejected package (bulky and heavy)
sort(150, 100, 100, 25)   # → "REJECTED"
```

## Running Tests

```bash
python package_sorter.py
```

This runs 13 comprehensive test cases covering all sorting scenarios and edge cases.

## Parameters

- `width` (float): Package width in centimeters
- `height` (float): Package height in centimeters  
- `length` (float): Package length in centimeters
- `mass` (float): Package mass in kilograms

## Returns

String indicating the destination stack: `"STANDARD"`, `"SPECIAL"`, or `"REJECTED"`
