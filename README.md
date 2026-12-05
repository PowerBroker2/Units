# Units

A header-only Arduino and C++11 library for direct unit conversions. Include
`<Units.h>` and call a named `constexpr` function.

```cpp
#include <Units.h>

double meters = FT_TO_M(1200);
double temperature = F_TO_C(68);
double pressure = PSI_TO_KPA(14.7);
double rotation = RPM_TO_RAD_PER_S(60);
double fuel = MPG_US_TO_L_PER_100KM(30);

constexpr double tripMeters = NMI_TO_M(12);
```

The direct API has no runtime parser, lookup table, converter object, or
heap allocation. A fixed linear pair compiles down to arithmetic on the
sample. A fixed offset adds an offset term, and a reciprocal conversion
uses division. Logarithmic conversions do additional math.

## Find a conversion

Use `SOURCE_TO_DESTINATION(value)`. Conversion directions are separate
functions. For example, `FT_TO_M()` and `M_TO_FT()` are both available.

| Quantity | Example calls |
| --- | --- |
| Distance, area, and volume | `NMI_TO_KM`, `PARSEC_TO_LY`, `FT2_TO_ACRE`, `US_BUSHEL_TO_US_DRY_QT` |
| Time and motion | `JULIAN_YR_TO_DY`, `KNOT_TO_MPS`, `G0_TO_FT_PER_S2`, `RPM_TO_HZ` |
| Angle | `DEGREES_TO_RADIANS`, `ARCMIN_TO_ARCSEC`, `SR_TO_SQUARE_DEG` |
| Mass, force, and torque | `TROY_OZ_TO_G`, `LB_TO_KG`, `LBF_TO_N`, `LBF_FT_TO_N_M` |
| Temperature and pressure | `F_TO_K`, `DELTA_F_TO_DELTA_C`, `ATM_TO_TORR`, `INHG_TO_HPA` |
| Energy, power, and fluids | `KWHR_TO_KJ`, `HP_TO_W`, `CENTIPOISE_TO_PA_S`, `FT3_PER_MIN_TO_L_PER_MIN` |
| Electrical and magnetic | `MAH_TO_COULOMB`, `OHM_TO_SIEMENS`, `GAUSS_TO_UT`, `WB_TO_MAXWELL` |
| Light, chemistry, and radiation | `FOOT_CANDLE_TO_LUX`, `MMOL_PER_L_TO_UMOL_PER_L`, `CI_TO_BQ`, `REM_TO_SV` |
| Information | `GIB_TO_MB`, `MB_PER_S_TO_MBPS`, `BYTE_TO_BIT` |
| Reciprocal and logarithmic | `MPG_IMP_TO_L_PER_100KM`, `KG_PER_M3_TO_L_PER_KG`, `HZ_TO_PERIOD_S`, `DBM_TO_W` |
| Spectroscopy | `HZ_TO_PHOTON_EV`, `PHOTON_EV_TO_VACUUM_WAVELENGTH_NM` |

Search [Units.h](src/Units.h) for function names, prefixes, and conversion
factors. Every built-in function has a Doxygen brief that spells out its
source and destination units. Editors can show that description on hover.

### Naming and conventions

- `GL`, `QT`, `PT`, and `CP` denote US liquid measures. Imperial, US dry,
  and survey measures are named explicitly. `MPG_US` and `MPG_IMP` use the
  corresponding gallon.
- `MW` means milliwatts, and `MEGAW` means megawatts. `MHZ` means megahertz,
  and `MILLIHZ` means millihertz. `MB` is a decimal megabyte, and `MIB` is a
  binary mebibyte. `G0` means standard gravity, and `G` means grams.
- Use `DEGREES_TO_RADIANS` and `RADIANS_TO_DEGREES` for plain angles.
  Arduino's `DEG_TO_RAD` and `RAD_TO_DEG` are numeric macros.
- Each temperature scale has separate helpers for readings and differences.
  For example, `F_TO_C(32)` is zero, and `DELTA_F_TO_DELTA_C(32)` is about
  17.78. In a compound expression, use a temperature difference.
- The catalog keeps distinct quantities such as absorbed dose and equivalent
  dose separate. The raw dimensions alone do not supply radiation weighting,
  fluid density, local atmospheric pressure, or calendar rules.

## Declare a direct function for any fixed pair

Compound units and prefixes give an open-ended number of combinations. If a
function isn't already named, declare one at file scope and use it exactly like
the built-in functions.

```cpp
#include <Units.h>

UNITS_DEFINE_CONVERSION(MG_PER_FT3_TO_UG_PER_L,
    Units::Milligram / Units::cube(Units::Foot),
    Units::Microgram / Units::Liter)

UNITS_DEFINE_CONVERSION(QUETTABYTES_TO_GIB,
    Units::scaled(Units::Byte, Units::Quetta),
    Units::Gibibyte)

constexpr double concentration = MG_PER_FT3_TO_UG_PER_L(1);
```

Arguments to the declaration must be compile-time unit definitions. Use `*`,
`/`, `square`, `cube`, or `power(unit, exponent)` to form a compound.
`scaled(unit, multiplier)` works with every SI or IEC prefix in the catalog
and with your own fixed multiplier. Use
`withOrigin(reference, multiplier, origin)` for a fixed offset. Zero of the new
unit corresponds to `origin` in the reference unit. An incompatible
pair fails when it is declared.

For inverse quantities, use `UNITS_DEFINE_RECIPROCAL`. The ordinary macro
never silently substitutes a reciprocal formula.

```cpp
UNITS_DEFINE_RECIPROCAL(PERIOD_MS_TO_HZ, Units::Millisecond, Units::Hertz)
constexpr double hz = PERIOD_MS_TO_HZ(20);
```

### Numeric range and contextual calculations

This API uses the platform's `double`. Some boards use the same precision
for `float` and `double`. A result can overflow or underflow if its magnitude
lies outside that type's range. Reciprocal conversions require a nonzero
input. Logarithmic conversions take positive magnitudes. A fixed logarithmic
reference is part of each name, such as 1 mW for dBm or 20 µPa for the sound
pressure level used here.

There is no finite list of every historical convention, compound, or custom
unit. The declaration macros cover compatible fixed-scale and fixed-offset
pairs within the numeric range of the target, along with explicitly declared
reciprocals. Situations such as converting standard gas volume to actual
volume or power level to voltage level require additional application data
such as pressure, temperature, or impedance.

## Maintainers

`Units.h` is generated from one catalog and checked in. Arduino builds use
the header directly. To add a named unit or edit a definition, update
[tools/generate_direct.py](tools/generate_direct.py) and regenerate the header.

```sh
python tools/generate_direct.py
python tools/generate_direct.py --check
cmake -S tests -B build/units
cmake --build build/units --config Release
ctest --test-dir build/units -C Release --output-on-failure
```

Reference definitions are documented in the
[BIPM SI Brochure](https://www.bipm.org/en/publications/si-brochure),
[NIST Handbook 44 unit tables](https://www.nist.gov/pml/owm/metric-si/unit-conversion),
[NIST SP 811 conversion factors](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8),
[NIST CODATA constants](https://physics.nist.gov/cuu/Constants/), and
[IEC 80000-13:2025](https://standards.iteh.ai/catalog/standards/clc/b9662425-a965-45c5-b48f-b11d00226251/en-iec-80000-13-2025).
