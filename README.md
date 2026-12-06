# pyava - Python 3

This is a Python API to control Avantes USB spectroscopes.

## Requirements

- Python 3.8 or newer
- NumPy
- PyUSB
- Matplotlib
- SciPy

Install dependencies:

```bash
python3 -m pip install numpy pyusb matplotlib scipy
```

## Usage

Run the module with an Avantes USB device attached:

```python
from avaspec import AS5216

spectrometer = AS5216()
``>
