"""Regenerate the header-only catalog and its named conversion pairs."""
import argparse
import itertools
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
GROUPS = []


def group(title, dimensions, rows, kind="Linear"):
    units = []
    for line in rows.strip().splitlines():
        token, name, scale = line.strip().split(maxsplit=2)
        scale, _, offset = scale.partition("|")
        units.append((token, name, scale.strip(), offset.strip() or "0"))
    GROUPS.append((title, dimensions, kind, units))


group("Ratios and concentration by proportion", (), """
ONE One 1
PERCENT Percent 1e-2
PERMILLE Permille 1e-3
BASIS_POINT BasisPoint 1e-4
PPM PartsPerMillion 1e-6
PPB PartsPerBillion 1e-9
PPT PartsPerTrillion 1e-12
PPQ PartsPerQuadrillion 1e-15
""")
group("Length", (1,), """
M Meter 1
DM Decimeter 1e-1
CM Centimeter 1e-2
MM Millimeter 1e-3
UM Micrometer 1e-6
NM Nanometer 1e-9
PM Picometer 1e-12
FM Femtometer 1e-15
KM Kilometer 1e3
ANGSTROM Angstrom 1e-10
IN Inch detail::inch
FT Foot detail::foot
Y Yard detail::yard
MI Mile detail::mile
NMI NauticalMile detail::nauticalMile
SURVEY_FT SurveyFoot 1200.0 / 3937
SURVEY_MI SurveyMile 5280.0 * 1200.0 / 3937
MIL Mil detail::inch / 1000
MICROINCH Microinch detail::inch / 1e6
POINT Point detail::inch / 72
PICA Pica detail::inch / 6
HAND Hand 4 * detail::inch
FATHOM Fathom 6 * detail::foot
ROD Rod 16.5 * detail::foot
CHAIN Chain 66 * detail::foot
LINK Link 0.66 * detail::foot
FURLONG Furlong 660 * detail::foot
AU AstronomicalUnit 149597870700.0
LY LightYear detail::speedOfLight * (365.25 * detail::day)
PARSEC Parsec 149597870700.0 * 648000.0 / detail::pi
KPARSEC Kiloparsec 149597870700.0 * 648000000.0 / detail::pi
""")
group("Area", (2,), """
M2 SquareMeter 1
KM2 SquareKilometer 1e6
DM2 SquareDecimeter 1e-2
CM2 SquareCentimeter 1e-4
MM2 SquareMillimeter 1e-6
UM2 SquareMicrometer 1e-12
IN2 SquareInch detail::inch * detail::inch
FT2 SquareFoot detail::foot * detail::foot
YD2 SquareYard detail::yard * detail::yard
MI2 SquareMile detail::mile * detail::mile
NMI2 SquareNauticalMile detail::nauticalMile * detail::nauticalMile
ARE Are 100
HA Hectare 1e4
ACRE Acre 43560.0 * detail::foot * detail::foot
SURVEY_ACRE SurveyAcre 43560.0 * (1200.0 / 3937) * (1200.0 / 3937)
BARN Barn 1e-28
""")
group("Volume", (3,), """
M3 CubicMeter 1
DM3 CubicDecimeter 1e-3
CM3 CubicCentimeter 1e-6
MM3 CubicMillimeter 1e-9
L Liter detail::litre
ML Milliliter 1e-6
UL Microliter 1e-9
NL Nanoliter 1e-12
DL Deciliter 1e-4
CL Centiliter 1e-5
HL Hectoliter 0.1
IN3 CubicInch detail::inch * detail::inch * detail::inch
FT3 CubicFoot detail::foot * detail::foot * detail::foot
YD3 CubicYard detail::yard * detail::yard * detail::yard
GL USGallon detail::gallonUS
QT USQuart detail::gallonUS / 4
PT USPint detail::gallonUS / 8
CP USCup detail::gallonUS / 16
FL_OZ USFluidOunce detail::gallonUS / 128
TBSP USTablespoon detail::gallonUS / 256
TSP USTeaspoon detail::gallonUS / 768
METRIC_CUP MetricCup 0.00025
IMP_GAL ImperialGallon detail::gallonImperial
IMP_QT ImperialQuart detail::gallonImperial / 4
IMP_PT ImperialPint detail::gallonImperial / 8
IMP_FL_OZ ImperialFluidOunce detail::gallonImperial / 160
BBL_US_OIL USOilBarrel 42 * detail::gallonUS
BBL_US_BEER USBeerBarrel 31 * detail::gallonUS
US_BUSHEL USDryBushel 2150.42 * detail::inch * detail::inch * detail::inch
US_PECK USDryPeck 2150.42 * detail::inch * detail::inch * detail::inch / 4
US_DRY_QT USDryQuart 2150.42 * detail::inch * detail::inch * detail::inch / 32
US_DRY_PT USDryPint 2150.42 * detail::inch * detail::inch * detail::inch / 64
AC_FT AcreFoot 43560.0 * detail::foot * detail::foot * detail::foot
""")
group("Time", (0, 0, 1), """
S Second 1
FS Femtosecond 1e-15
PS Picosecond 1e-12
NS Nanosecond 1e-9
US Microsecond 1e-6
MS Millisecond 1e-3
MIN Minute detail::minute
HR Hour detail::hour
DY Day detail::day
WK Week 7 * detail::day
FORTNIGHT Fortnight 14 * detail::day
JULIAN_YR JulianYear 365.25 * detail::day
JULIAN_CENTURY JulianCentury 36525 * detail::day
""")
group("Mass", (0, 1), """
KG Kilogram 1
G Gram 1e-3
MG Milligram 1e-6
UG Microgram 1e-9
NG Nanogram 1e-12
PG Picogram 1e-15
OZ Ounce detail::ounce
LB Pound detail::pound
GR Grain detail::pound / 7000
ST Stone 14 * detail::pound
DR Dram detail::pound / 256
T_TONNE Tonne 1e3
SHORT_TON USTon 2000 * detail::pound
LONG_TON ImperialTon 2240 * detail::pound
US_CWT USHundredweight 100 * detail::pound
IMP_CWT ImperialHundredweight 112 * detail::pound
SLUG Slug detail::poundForce / detail::foot
TROY_OZ TroyOunce 480 * detail::pound / 7000
TROY_LB TroyPound 5760 * detail::pound / 7000
PENNYWEIGHT Pennyweight 24 * detail::pound / 7000
CARAT Carat 0.0002
DALTON Dalton 1.66053906892e-27
""")
group("Speed", (1, 0, -1), """
MPS MeterPerSecond 1
KPH KilometerPerHour 1e3 / detail::hour
MPH MilePerHour detail::mile / detail::hour
KNOT Knot detail::nauticalMile / detail::hour
FPS FootPerSecond detail::foot
FT_PER_MIN FootPerMinute detail::foot / detail::minute
IN_PER_S InchPerSecond detail::inch
IN_PER_MIN InchPerMinute detail::inch / detail::minute
CM_PER_S CentimeterPerSecond 1e-2
MM_PER_S MillimeterPerSecond 1e-3
KM_PER_S KilometerPerSecond 1e3
MI_PER_S MilePerSecond detail::mile
C_LIGHT SpeedOfLight detail::speedOfLight
""")
group("Acceleration", (1, 0, -2), """
M_PER_S2 MeterPerSecondSquared 1
CM_PER_S2 CentimeterPerSecondSquared 1e-2
MM_PER_S2 MillimeterPerSecondSquared 1e-3
FT_PER_S2 FootPerSecondSquared detail::foot
IN_PER_S2 InchPerSecondSquared detail::inch
G0 StandardGravity detail::gravity
MILLIG0 MilliStandardGravity detail::gravity / 1000
MICROG0 MicroStandardGravity detail::gravity / 1e6
GALILEO Galileo 1e-2
MGALILEO Milligalileo 1e-5
""")
group("Jerk", (1, 0, -3), """
M_PER_S3 MeterPerSecondCubed 1
FT_PER_S3 FootPerSecondCubed detail::foot
G0_PER_S StandardGravityPerSecond detail::gravity
""")
group("Plane angle", (0, 0, 0, 0, 0, 0, 0, 1), """
RAD Radian 1
MRAD Milliradian 1e-3
URAD Microradian 1e-6
DEG Degree detail::degree
REV Revolution detail::revolution
GON Gradian detail::pi / 200
ARCMIN Arcminute detail::degree / 60
ARCSEC Arcsecond detail::degree / 3600
MAS Milliarcsecond detail::degree / 3600000
UAS Microarcsecond detail::degree / 3600000000.0
NATO_MIL NATOAngularMil detail::revolution / 6400
""")
group("Solid angle", (0, 0, 0, 0, 0, 0, 0, 2), """
SR Steradian 1
MSR Millisteradian 1e-3
SQUARE_DEG SquareDegree detail::degree * detail::degree
SPHERE FullSphere 4 * detail::pi
HEMISPHERE Hemisphere 2 * detail::pi
""")
group("Angular rate", (0, 0, -1, 0, 0, 0, 0, 1), """
RAD_PER_S RadianPerSecond 1
DEG_PER_S DegreePerSecond detail::degree
DEG_PER_HR DegreePerHour detail::degree / detail::hour
MRAD_PER_S MilliradianPerSecond 1e-3
RPM RevolutionPerMinute detail::revolution / detail::minute
RPS RevolutionPerSecond detail::revolution
REV_PER_HR RevolutionPerHour detail::revolution / detail::hour
""")
group("Cyclic frequency", (0, 0, -1), """
HZ Hertz 1
MILLIHZ Millihertz 1e-3
MICROHZ Microhertz 1e-6
KHZ Kilohertz 1e3
MHZ Megahertz 1e6
GHZ Gigahertz 1e9
THZ Terahertz 1e12
CYCLES_PER_MIN CyclesPerMinute 1.0 / detail::minute
CYCLES_PER_HR CyclesPerHour 1.0 / detail::hour
""", "Frequency")
group("Angular acceleration", (0, 0, -2, 0, 0, 0, 0, 1), """
RAD_PER_S2 RadianPerSecondSquared 1
DEG_PER_S2 DegreePerSecondSquared detail::degree
RPM_PER_S RevolutionPerMinutePerSecond detail::revolution / detail::minute
""")
group("Absolute temperature", (0, 0, 0, 0, 1), """
K Kelvin 1
C Celsius 1 | detail::celsiusZero
F Fahrenheit detail::fahrenheitStep | detail::fahrenheitZero
R Rankine detail::fahrenheitStep
REAUMUR Reaumur 1.25 | detail::celsiusZero
""", "Temperature")
group("Temperature differences", (0, 0, 0, 0, 1), """
DELTA_K DeltaKelvin 1
DELTA_C DeltaCelsius 1
DELTA_F DeltaFahrenheit detail::fahrenheitStep
DELTA_R DeltaRankine detail::fahrenheitStep
DELTA_REAUMUR DeltaReaumur 1.25
MILLIK MillikelvinDifference 1e-3
""", "TemperatureChange")
group("Temperature rate", (0, 0, -1, 0, 1), """
K_PER_S KelvinPerSecond 1
C_PER_MIN CelsiusPerMinute 1.0 / detail::minute
F_PER_MIN FahrenheitPerMinute detail::fahrenheitStep / detail::minute
K_PER_HR KelvinPerHour 1.0 / detail::hour
""")
group("Force", (1, 1, -2), """
N Newton 1
MN Millinewton 1e-3
KN Kilonewton 1e3
DYN Dyne 1e-5
LBF PoundForce detail::poundForce
OZF OunceForce detail::poundForce / 16
KIP Kip 1000 * detail::poundForce
KGF KilogramForce detail::gravity
GF GramForce detail::gravity / 1000
TONF_US USTonForce 2000 * detail::poundForce
POUNDAL Poundal detail::pound * detail::foot
""")
group("Pressure and stress", (-1, 1, -2), """
PA Pascal 1
HPA Hectopascal 1e2
KPA Kilopascal 1e3
MPA Megapascal 1e6
GPA Gigapascal 1e9
UPA Micropascal 1e-6
BAR Bar 1e5
MBAR Millibar 1e2
ATM Atmosphere detail::standardAtmosphere
PSI PoundPerSquareInch detail::pascalsPerPsi
KSI KipPerSquareInch 1000 * detail::pascalsPerPsi
PSF PoundForcePerSquareFoot detail::poundForce / (detail::foot * detail::foot)
TORR Torr detail::pascalsPerTorr
MTORR Millitorr detail::pascalsPerTorr / 1000
MMHG MillimeterOfMercury detail::pascalsPerMillimeterOfMercury
INHG InchOfMercuryConventional 25.4 * detail::pascalsPerMillimeterOfMercury
MMH2O MillimeterOfWaterConventional detail::gravity
CMH2O CentimeterOfWaterConventional 10 * detail::gravity
INH2O InchOfWaterConventional 25.4 * detail::gravity
BARYE Barye 0.1
KGF_PER_CM2 KilogramForcePerSquareCentimeter 1e4 * detail::gravity
""")
group("Energy, work, and heat", (2, 1, -2), """
J Joule 1
MJ MilliJoule 1e-3
KJ Kilojoule 1e3
MEGAJ Megajoule 1e6
GJ Gigajoule 1e9
BTU BritishThermalUnit detail::btuIT
BTU_TH ThermochemicalBtu (1000 * detail::pound) * detail::fahrenheitStep * detail::calorie
CAL Calorie detail::calorie
KCAL Kilocalorie 1e3 * detail::calorie
CAL_IT InternationalTableCalorie 4.1868
KCAL_IT InternationalTableKilocalorie 4186.8
WHR WattHour detail::hour
KWHR KilowattHour 1e3 * detail::hour
MWHR MegawattHour 1e6 * detail::hour
GWHR GigawattHour 1e9 * detail::hour
EV ElectronVolt detail::electronVolt
KEV KiloelectronVolt 1e3 * detail::electronVolt
MEV MegaelectronVolt 1e6 * detail::electronVolt
GEV GigaelectronVolt 1e9 * detail::electronVolt
TEV TeraelectronVolt 1e12 * detail::electronVolt
ERG Erg 1e-7
FT_LBF FootPoundEnergy detail::foot * detail::poundForce
IN_LBF InchPoundEnergy detail::inch * detail::poundForce
THERM_EC EuropeanTherm 105506000.0
THERM_US USTherm 105480400.0
TON_TNT TonneTNT 4.184e9
""")
group("Power", (2, 1, -3), """
W Watt 1
UW Microwatt 1e-6
MW Milliwatt 1e-3
KW Kilowatt 1e3
MEGAW Megawatt 1e6
GW Gigawatt 1e9
HP MechanicalHorsepower 550 * detail::foot * detail::poundForce
HP_METRIC MetricHorsepower 75 * detail::gravity
HP_ELEC ElectricalHorsepower 746
BTU_PER_HR BtuPerHour detail::btuIT / detail::hour
TON_REFRIG TonOfRefrigeration 12000 * detail::btuIT / detail::hour
ERG_PER_S ErgPerSecond 1e-7
""")
group("Torque", (2, 1, -2, 0, 0, 0, 0, -1), """
N_M NewtonMeterTorque 1
N_CM NewtonCentimeterTorque 1e-2
N_MM NewtonMillimeterTorque 1e-3
LBF_FT PoundFootTorque detail::poundForce * detail::foot
LBF_IN PoundInchTorque detail::poundForce * detail::inch
KGF_CM KilogramForceCentimeterTorque detail::gravity / 100
OZF_IN OunceForceInchTorque detail::poundForce * detail::inch / 16
""")
group("Momentum and impulse", (1, 1, -1), """
N_S NewtonSecond 1
KG_M_PER_S KilogramMeterPerSecond 1
LBF_S PoundForceSecond detail::poundForce
LB_FT_PER_S PoundFootPerSecond detail::pound * detail::foot
""")
group("Moment of inertia", (2, 1), """
KG_M2 KilogramSquareMeter 1
KG_CM2 KilogramSquareCentimeter 1e-4
G_CM2 GramSquareCentimeter 1e-7
LB_FT2 PoundSquareFoot detail::pound * detail::foot * detail::foot
SLUG_FT2 SlugSquareFoot detail::poundForce * detail::foot
""")
group("Density", (-3, 1), """
KG_PER_M3 KilogramPerCubicMeter 1
G_PER_CM3 GramPerCubicCentimeter 1e3
G_PER_ML GramPerMilliliter 1e3
KG_PER_L KilogramPerLiter 1e3
G_PER_L GramPerLiter 1
LB_PER_FT3 PoundPerCubicFoot detail::pound / (detail::foot * detail::foot * detail::foot)
LB_PER_IN3 PoundPerCubicInch detail::pound / (detail::inch * detail::inch * detail::inch)
LB_PER_GL PoundPerUSGallon detail::pound / detail::gallonUS
LB_PER_IMP_GAL PoundPerImperialGallon detail::pound / detail::gallonImperial
""")
group("Mass flow", (0, 1, -1), """
KG_PER_S KilogramPerSecond 1
KG_PER_MIN KilogramPerMinute 1.0 / detail::minute
KG_PER_HR KilogramPerHour 1.0 / detail::hour
G_PER_S GramPerSecond 1e-3
LB_PER_S PoundPerSecond detail::pound
LB_PER_MIN PoundPerMinute detail::pound / detail::minute
LB_PER_HR PoundPerHour detail::pound / detail::hour
T_TONNE_PER_HR TonnePerHour 1e3 / detail::hour
""")
group("Volume flow", (3, 0, -1), """
M3_PER_S CubicMeterPerSecond 1
M3_PER_HR CubicMeterPerHour 1.0 / detail::hour
L_PER_S LiterPerSecond detail::litre
L_PER_MIN LiterPerMinute detail::litre / detail::minute
L_PER_HR LiterPerHour detail::litre / detail::hour
ML_PER_S MilliliterPerSecond 1e-6
ML_PER_MIN MilliliterPerMinute 1e-6 / detail::minute
GL_PER_S USGallonPerSecond detail::gallonUS
GL_PER_MIN USGallonPerMinute detail::gallonUS / detail::minute
GL_PER_HR USGallonPerHour detail::gallonUS / detail::hour
IMP_GAL_PER_MIN ImperialGallonPerMinute detail::gallonImperial / detail::minute
FT3_PER_S CubicFootPerSecond detail::foot * detail::foot * detail::foot
FT3_PER_MIN CubicFootPerMinute detail::foot * detail::foot * detail::foot / detail::minute
BBL_PER_DY USOilBarrelPerDay 42 * detail::gallonUS / detail::day
""")
group("Dynamic viscosity", (-1, 1, -1), """
PA_S PascalSecond 1
MPA_S MillipascalSecond 1e-3
POISE Poise 0.1
CENTIPOISE Centipoise 1e-3
LB_PER_FT_S PoundPerFootSecond detail::pound / detail::foot
""")
group("Kinematic viscosity and diffusivity", (2, 0, -1), """
M2_PER_S SquareMeterPerSecond 1
MM2_PER_S SquareMillimeterPerSecond 1e-6
STOKES Stokes 1e-4
CENTISTOKES Centistokes 1e-6
FT2_PER_S SquareFootPerSecond detail::foot * detail::foot
""")
group("Surface tension and spring rate", (0, 1, -2), """
N_PER_M NewtonPerMeter 1
MN_PER_M MillinewtonPerMeter 1e-3
DYN_PER_CM DynePerCentimeter 1e-3
LBF_PER_IN PoundForcePerInch detail::poundForce / detail::inch
LBF_PER_FT PoundForcePerFoot detail::poundForce / detail::foot
""")
group("Electric current", (0, 0, 0, 1), """
AMP Ampere 1
MILLIAMP Milliampere 1e-3
MICROAMP Microampere 1e-6
NANOAMP Nanoampere 1e-9
KILOAMP Kiloampere 1e3
ABAMP Abampere 10
STATAMP Statampere 1.0 / 2997924580.0
""")
group("Electric charge", (0, 0, 1, 1), """
COULOMB Coulomb 1
MILLICOULOMB Millicoulomb 1e-3
MICROCOULOMB Microcoulomb 1e-6
NANOCOULOMB Nanocoulomb 1e-9
PICOCOULOMB Picocoulomb 1e-12
AH AmpereHour detail::hour
MAH MilliampereHour detail::hour / 1000
UAH MicroampereHour detail::hour / 1e6
E_CHARGE ElementaryCharge 1.602176634e-19
STATCOULOMB Statcoulomb 1.0 / 2997924580.0
ABCOULOMB Abcoulomb 10
""")
group("Voltage", (2, 1, -3, -1), """
V Volt 1
MV Millivolt 1e-3
UV Microvolt 1e-6
NV Nanovolt 1e-9
KV Kilovolt 1e3
ABVOLT Abvolt 1e-8
STATVOLT Statvolt 299.792458
""")
group("Resistance", (2, 1, -3, -2), """
OHM Ohm 1
MOHM Milliohm 1e-3
UOHM Microohm 1e-6
KOHM Kilohm 1e3
MEGAOHM Megaohm 1e6
GIGAOHM Gigaohm 1e9
ABOHM Abohm 1e-9
""")
group("Conductance", (-2, -1, 3, 2), """
SIEMENS Siemens 1
MILLISIEMENS Millisiemens 1e-3
MICROSIEMENS Microsiemens 1e-6
MHOS Mho 1
""")
group("Capacitance", (-2, -1, 4, 2), """
FARAD Farad 1
MF Millifarad 1e-3
UF Microfarad 1e-6
NF Nanofarad 1e-9
PF Picofarad 1e-12
FF Femtofarad 1e-15
""")
group("Inductance", (2, 1, -2, -2), """
H Henry 1
MH Millihenry 1e-3
UH Microhenry 1e-6
NH Nanohenry 1e-9
ABHENRY Abhenry 1e-9
""")
group("Magnetic flux density", (0, 1, -2, -1), """
TESLA Tesla 1
MT Millitesla 1e-3
UT Microtesla 1e-6
NT Nanotesla 1e-9
PTESLA Picotesla 1e-12
GAUSS Gauss detail::teslasPerGauss
MGAUSS Milligauss 1e-3 * detail::teslasPerGauss
GAMMA Gamma 1e-9
""")
group("Magnetic flux", (2, 1, -2, -1), """
WB Weber 1
MWB Milliweber 1e-3
UWB Microweber 1e-6
MAXWELL Maxwell 1e-8
""")
group("Magnetic field strength", (-1, 0, 0, 1), """
AMP_PER_M AmperePerMeter 1
KA_PER_M KiloamperePerMeter 1e3
OERSTED Oersted 1000 / (4 * detail::pi)
""")
group("Radiation activity", (0, 0, -1), """
BQ Becquerel 1
KBQ Kilobecquerel 1e3
MBQ Megabecquerel 1e6
GBQ Gigabecquerel 1e9
CI Curie 3.7e10
MCI Millicurie 3.7e7
UCI Microcurie 3.7e4
PCI Picocurie 3.7e-2
DPM DecaysPerMinute 1.0 / detail::minute
""", "Activity")
group("Radiation absorbed dose", (2, 0, -2), """
GY Gray 1
MGY Milligray 1e-3
UGY Microgray 1e-6
RAD_DOSE RadAbsorbedDose 0.01
""", "AbsorbedDose")
group("Radiation equivalent dose", (2, 0, -2), """
SV Sievert 1
MSV Millisievert 1e-3
USV Microsievert 1e-6
REM Rem 0.01
MREM Millirem 1e-5
""", "EquivalentDose")
group("Exposure", (0, -1, 1, 1), """
C_PER_KG CoulombPerKilogram 1
ROENTGEN Roentgen 2.58e-4
MROENTGEN Milliroentgen 2.58e-7
""")
group("Amount of substance", (0, 0, 0, 0, 0, 1), """
MOL Mole 1
KMOL Kilomole 1e3
MMOL Millimole 1e-3
UMOL Micromole 1e-6
NMOL Nanomole 1e-9
ENTITY ChemicalEntity 1.0 / 6.02214076e23
""")
group("Amount concentration", (-3, 0, 0, 0, 0, 1), """
MOL_PER_M3 MolePerCubicMeter 1
MOL_PER_L Molar 1e3
MMOL_PER_L Millimolar 1
UMOL_PER_L Micromolar 1e-3
NMOL_PER_L Nanomolar 1e-6
""")
group("Molality", (0, -1, 0, 0, 0, 1), """
MOL_PER_KG MolePerKilogram 1
MMOL_PER_KG MillimolePerKilogram 1e-3
UMOL_PER_KG MicromolePerKilogram 1e-6
""")
group("Catalytic activity", (0, 0, -1, 0, 0, 1), """
KAT Katal 1
MKAT Millikatal 1e-3
UKAT Microkatal 1e-6
NKAT Nanokatal 1e-9
ENZYME_U EnzymeUnit 1e-6 / detail::minute
""")
group("Luminous intensity and flux", (0, 0, 0, 0, 0, 0, 1), """
CD Candela 1
MCD Millicandela 1e-3
KCD Kilocandela 1e3
""")
group("Luminous flux", (0, 0, 0, 0, 0, 0, 1, 2), """
LM Lumen 1
MLM Millilumen 1e-3
KLM Kilolumen 1e3
""")
group("Illuminance", (-2, 0, 0, 0, 0, 0, 1, 2), """
LUX Lux 1
MLUX Millilux 1e-3
FOOT_CANDLE FootCandle 1.0 / (detail::foot * detail::foot)
PHOT Phot 1e4
NOX Nox 1e-3
""")
group("Luminance", (-2, 0, 0, 0, 0, 0, 1), """
NIT Nit 1
STILB Stilb 1e4
LAMBERT Lambert 1e4 / detail::pi
FOOT_LAMBERT FootLambert 1.0 / (detail::pi * detail::foot * detail::foot)
APOSTILB Apostilb 1.0 / detail::pi
""")
group("Information", (0, 0, 0, 0, 0, 0, 0, 0, 1), """
BIT Bit 1
NIBBLE Nibble 4
BYTE Byte 8
KB Kilobyte 8e3
MB Megabyte 8e6
GB Gigabyte 8e9
TB Terabyte 8e12
PB Petabyte 8e15
EB Exabyte 8e18
ZB Zettabyte 8e21
YB Yottabyte 8e24
RB Ronnabyte 8e27
QB Quettabyte 8e30
KIB Kibibyte 8192.0
MIB Mebibyte 8388608.0
GIB Gibibyte 8589934592.0
TIB Tebibyte 8796093022208.0
PIB Pebibyte 9007199254740992.0
EIB Exbibyte 9223372036854775808.0
ZIB Zebibyte 9444732965739290427392.0
YIB Yobibyte 9671406556917033397649408.0
RIB Robibyte 9903520314283042199192993792.0
QIB Quebibyte 10141204801825835211973625643008.0
KBIT Kilobit 1e3
MBIT Megabit 1e6
GBIT Gigabit 1e9
TBIT Terabit 1e12
PBIT Petabit 1e15
EBIT Exabit 1e18
ZBIT Zettabit 1e21
YBIT Yottabit 1e24
RBIT Ronnabit 1e27
QBIT Quettabit 1e30
KIBIT Kibibit 1024.0
MIBIT Mebibit 1048576.0
GIBIT Gibibit 1073741824.0
TIBIT Tebibit 1099511627776.0
PIBIT Pebibit 1125899906842624.0
EIBIT Exbibit 1152921504606846976.0
ZIBIT Zebibit 1180591620717411303424.0
YIBIT Yobibit 1208925819614629174706176.0
RIBIT Robibit 1237940039285380274899124224.0
QIBIT Quebibit 1267650600228229401496703205376.0
""")
group("Data rate", (0, 0, -1, 0, 0, 0, 0, 0, 1), """
BPS BitPerSecond 1
KBPS KilobitPerSecond 1e3
MBPS MegabitPerSecond 1e6
GBPS GigabitPerSecond 1e9
TBPS TerabitPerSecond 1e12
BYTE_PER_S BytePerSecond 8
KB_PER_S KilobytePerSecond 8e3
MB_PER_S MegabytePerSecond 8e6
GB_PER_S GigabytePerSecond 8e9
KIB_PER_S KibibytePerSecond 8192.0
MIB_PER_S MebibytePerSecond 8388608.0
GIB_PER_S GibibytePerSecond 8589934592.0
""")
group("Reciprocal length", (-1,), """
PER_M PerMeter 1
PER_CM PerCentimeter 1e2
DIOPTER Diopter 1
PER_IN PerInch 1.0 / detail::inch
PER_FT PerFoot 1.0 / detail::foot
""")
group("Thermal conductance", (2, 1, -3, 0, -1), """
W_PER_K WattPerKelvin 1
MW_PER_K MilliwattPerKelvin 1e-3
BTU_PER_HR_F BtuPerHourFahrenheit detail::btuIT / (detail::hour * detail::fahrenheitStep)
""")
group("Thermal conductivity", (1, 1, -3, 0, -1), """
W_PER_M_K WattPerMeterKelvin 1
MW_PER_M_K MilliwattPerMeterKelvin 1e-3
BTU_PER_HR_FT_F BtuPerHourFootFahrenheit detail::btuIT / (detail::hour * detail::foot * detail::fahrenheitStep)
""")
group("Heat capacity", (2, 1, -2, 0, -1), """
J_PER_K JoulePerKelvin 1
CAL_PER_C CaloriePerCelsius detail::calorie
BTU_PER_F BtuPerFahrenheit detail::btuIT / detail::fahrenheitStep
""")
group("Specific energy", (2, 0, -2), """
J_PER_KG JoulePerKilogram 1
KJ_PER_KG KilojoulePerKilogram 1e3
BTU_PER_LB BtuPerPound detail::btuIT / detail::pound
""")
group("Specific heat capacity", (2, 0, -2, 0, -1), """
J_PER_KG_K JoulePerKilogramKelvin 1
KJ_PER_KG_K KilojoulePerKilogramKelvin 1e3
CAL_PER_G_C CaloriePerGramCelsius 1e3 * detail::calorie
BTU_PER_LB_F BtuPerPoundFahrenheit detail::btuIT / (detail::pound * detail::fahrenheitStep)
""")
group("Power levels", (2, 1, -3), """
DBW DecibelWatt 1
DBM DecibelMilliwatt 1 | -30
DBUW DecibelMicrowatt 1 | -60
""", "PowerLevel")
group("Voltage levels", (2, 1, -3, -1), """
DBV DecibelVolt 1
DBUV DecibelMicrovolt 1 | -120
DBU DecibelUnloaded 1 | -2.218487496163563
""", "VoltageLevel")
group("Sound pressure levels", (-1, 1, -2), """
DB_SPL DecibelSoundPressureLevel 1
BEL_SPL BelSoundPressureLevel 10
""", "SoundPressureLevel")
group("Musical intervals", (), """
CENT MusicalCent 1
SEMITONE Semitone 100
OCTAVE Octave 1200
""", "NoteInterval")
group("Fuel economy as distance per volume", (-2,), """
KM_PER_L KilometerPerLiter 1e3 / detail::litre
MPG_US MilesPerUSGallon detail::mile / detail::gallonUS
MPG_IMP MilesPerImperialGallon detail::mile / detail::gallonImperial
MI_PER_L MilePerLiter detail::mile / detail::litre
""", "DistancePerFuel")
group("Fuel consumption as volume per distance", (2,), """
L_PER_100KM LiterPer100Kilometers detail::litre / 1e5
L_PER_KM LiterPerKilometer detail::litre / 1e3
ML_PER_KM MilliliterPerKilometer 1e-6 / 1e3
US_GAL_PER_100MI USGallonPer100Miles detail::gallonUS / (100 * detail::mile)
IMP_GAL_PER_100MI ImperialGallonPer100Miles detail::gallonImperial / (100 * detail::mile)
""", "FuelPerDistance")
group("Electric field", (1, 1, -3, -1), """
V_PER_M VoltPerMeter 1
V_PER_CM VoltPerCentimeter 1e2
KV_PER_M KilovoltPerMeter 1e3
V_PER_IN VoltPerInch 1.0 / detail::inch
""")
group("Electrical resistivity", (3, 1, -3, -2), """
OHM_M OhmMeter 1
OHM_CM OhmCentimeter 1e-2
UOHM_CM MicroohmCentimeter 1e-8
OHM_FT OhmFoot detail::foot
""")
group("Electrical conductivity", (-3, -1, 3, 2), """
S_PER_M SiemensPerMeter 1
S_PER_CM SiemensPerCentimeter 1e2
MS_PER_CM MillisiemensPerCentimeter 1e-1
US_PER_CM MicrosiemensPerCentimeter 1e-4
""")
group("Electrical current density", (-2, 0, 0, 1), """
A_PER_M2 AmperePerSquareMeter 1
A_PER_CM2 AmperePerSquareCentimeter 1e4
A_PER_MM2 AmperePerSquareMillimeter 1e6
A_PER_IN2 AmperePerSquareInch 1.0 / (detail::inch * detail::inch)
""")
group("Magnetic reluctance", (-2, -1, 2, 2), """
AMP_PER_WB AmperePerWeber 1
PER_HENRY PerHenry 1
""")
group("Mass concentration", (-3, 1), """
MG_PER_L MilligramPerLiter 1e-3
UG_PER_L MicrogramPerLiter 1e-6
MG_PER_DL MilligramPerDeciliter 1e-2
MG_PER_M3 MilligramPerCubicMeter 1e-6
UG_PER_M3 MicrogramPerCubicMeter 1e-9
NG_PER_M3 NanogramPerCubicMeter 1e-12
""")
group("Linear density", (-1, 1), """
KG_PER_M KilogramPerMeter 1
G_PER_M GramPerMeter 1e-3
LB_PER_FT PoundPerFoot detail::pound / detail::foot
TEX Tex 1e-6
DTEX Decitex 1e-7
DENIER Denier 1e-3 / 9000
""")
group("Areal density", (-2, 1), """
KG_PER_M2 KilogramPerSquareMeter 1
G_PER_M2 GramPerSquareMeter 1e-3
LB_PER_FT2 PoundPerSquareFoot detail::pound / (detail::foot * detail::foot)
OZ_PER_YD2 OuncePerSquareYard detail::ounce / (detail::yard * detail::yard)
""")
group("Irradiance and heat flux", (0, 1, -3), """
W_PER_M2 WattPerSquareMeter 1
W_PER_CM2 WattPerSquareCentimeter 1e4
MW_PER_CM2 MilliwattPerSquareCentimeter 10
BTU_PER_HR_FT2 BtuPerHourSquareFoot detail::btuIT / (detail::hour * detail::foot * detail::foot)
""")
group("Thermal expansion and temperature coefficient", (0, 0, 0, 0, -1), """
PER_K PerKelvin 1
PPM_PER_K PartsPerMillionPerKelvin 1e-6
PPM_PER_F PartsPerMillionPerFahrenheit 1e-6 / detail::fahrenheitStep
PERCENT_PER_K PercentPerKelvin 1e-2
""")
group("Temperature gradient", (-1, 0, 0, 0, 1), """
K_PER_M KelvinPerMeter 1
K_PER_KM KelvinPerKilometer 1e-3
F_PER_FT FahrenheitPerFoot detail::fahrenheitStep / detail::foot
""")
group("Dose rate", (2, 0, -3), """
GY_PER_S GrayPerSecond 1
GY_PER_HR GrayPerHour 1.0 / detail::hour
MGY_PER_HR MilligrayPerHour 1e-3 / detail::hour
""", "AbsorbedDose")
group("Equivalent dose rate", (2, 0, -3), """
SV_PER_S SievertPerSecond 1
SV_PER_HR SievertPerHour 1.0 / detail::hour
USV_PER_HR MicrosievertPerHour 1e-6 / detail::hour
MREM_PER_HR MilliremPerHour 1e-5 / detail::hour
""", "EquivalentDose")
group("Apparent power", (2, 1, -3), """
VA VoltAmpere 1
KVA KilovoltAmpere 1e3
MEGAVA MegavoltAmpere 1e6
""", "ApparentPower")
group("Reactive power", (2, 1, -3), """
VAR ReactiveVoltAmpere 1
KVAR Kilovar 1e3
MEGAVAR Megavar 1e6
""", "ReactivePower")
group("Electromagnetic fluence and radiant exposure", (0, 1, -2), """
J_PER_M2 JoulePerSquareMeter 1
J_PER_CM2 JoulePerSquareCentimeter 1e4
MJ_PER_CM2 MillijoulePerSquareCentimeter 10
LANGLEY Langley detail::calorie * 1e4
""")
group("Linear momentum flux and magnetic energy density", (-1, 1, -2), """
J_PER_M3 JoulePerCubicMeter 1
ERG_PER_CM3 ErgPerCubicCentimeter 0.1
KWHR_PER_L KilowattHourPerLiter 1e6 * detail::hour
""")
group("Acoustic impedance", (-2, 1, -1), """
RAYL Rayl 1
KRAYL Kilorayl 1e3
MRAYL Megarayl 1e6
""")
group("Modulation rate", (0, 0, -1), """
BAUD Baud 1
KBAUD Kilobaud 1e3
MBAUD Megabaud 1e6
""", "SymbolRate")
group("Specific volume", (3, -1), """
M3_PER_KG CubicMeterPerKilogram 1
L_PER_KG LiterPerKilogram detail::litre
L_PER_G LiterPerGram 1
ML_PER_G MilliliterPerGram 1e-3
FT3_PER_LB CubicFootPerPound detail::foot * detail::foot * detail::foot / detail::pound
GL_PER_LB USGallonPerPound detail::gallonUS / detail::pound
""")
group("Thermal resistance", (-2, -1, 3, 0, 1), """
K_PER_W KelvinPerWatt 1
C_PER_W CelsiusDifferencePerWatt 1
F_PER_W FahrenheitDifferencePerWatt detail::fahrenheitStep
HR_F_PER_BTU HourFahrenheitPerBtu detail::hour * detail::fahrenheitStep / detail::btuIT
""")
group("Elastance", (2, 1, -4, -2), """
DARAF Daraf 1
KILODARAF Kilodaraf 1e3
PER_UF PerMicrofarad 1e6
""")



# Alternate abbreviations use the same unit definition and conversion rules.
ALIASES = {
    "M_PER_S": "MPS", "FT_PER_S": "FPS", "KM_PER_HR": "KPH",
    "MI_PER_HR": "MPH", "RADPERS": "RAD_PER_S",
}

# Factor constants are generated from the same definitions as the functions.
FACTORS = (
    "CM DM FT IN KM M MI MM Y",
    "DY HR MIN MS NS S US",
    "G KG LB OZ",
    "CM3 CP GL L ML PT QT",
    "DYN LBF N",
    "BTU CAL J KCAL KJ KWHR WHR",
    "MW W",
    "DEG RAD",
    "GHZ HZ KHZ MHZ RADPERS THZ",
)

PREFIXES = (
    ("Quetta", "1e30"), ("Ronna", "1e27"), ("Yotta", "1e24"), ("Zetta", "1e21"),
    ("Exa", "1e18"), ("Peta", "1e15"), ("Tera", "1e12"), ("Giga", "1e9"),
    ("Mega", "1e6"), ("Kilo", "1e3"), ("Hecto", "1e2"), ("Deca", "1e1"),
    ("Deci", "1e-1"), ("Centi", "1e-2"), ("Milli", "1e-3"), ("Micro", "1e-6"),
    ("Nano", "1e-9"), ("Pico", "1e-12"), ("Femto", "1e-15"), ("Atto", "1e-18"),
    ("Zepto", "1e-21"), ("Yocto", "1e-24"), ("Ronto", "1e-27"), ("Quecto", "1e-30"),
    *((name, f"{2**(10*power)}.0") for power, name in enumerate(
        ("Kibi", "Mebi", "Gibi", "Tebi", "Pebi", "Exbi", "Zebi", "Yobi", "Robi", "Quebi"), 1)),
)

LABELS = {
    "Celsius": "degrees Celsius", "Fahrenheit": "degrees Fahrenheit",
    "Rankine": "degrees Rankine", "Reaumur": "degrees Reaumur",
    "DeltaKelvin": "temperature differences in kelvins",
    "DeltaCelsius": "temperature differences in degrees Celsius",
    "DeltaFahrenheit": "temperature differences in degrees Fahrenheit",
    "DeltaRankine": "temperature differences in degrees Rankine",
    "DeltaReaumur": "temperature differences in degrees Reaumur",
    "CelsiusPerMinute": "degrees Celsius per minute",
    "FahrenheitPerMinute": "degrees Fahrenheit per minute",
    "Foot": "international feet", "Inch": "inches", "Mile": "international miles",
    "SurveyFoot": "U.S. survey feet", "SurveyMile": "U.S. survey miles",
    "Mole": "moles", "Molar": "moles per liter", "Millimolar": "millimoles per liter",
    "Micromolar": "micromoles per liter", "Nanomolar": "nanomoles per liter",
    "Calorie": "thermochemical calories", "Kilocalorie": "thermochemical kilocalories",
    "BritishThermalUnit": "International Table British thermal units",
    "ThermochemicalBtu": "thermochemical British thermal units",
    "BtuPerHour": "International Table British thermal units per hour",
    "StandardGravity": "multiples of standard gravity",
    "MilliStandardGravity": "thousandths of standard gravity",
    "MicroStandardGravity": "millionths of standard gravity",
    "RadianPerSecond": "radians per second", "RevolutionPerMinute": "revolutions per minute",
    "DecibelWatt": "dBW, referenced to 1 watt",
    "DecibelMilliwatt": "dBm, referenced to 1 milliwatt",
    "DecibelMicrowatt": "dBµW, referenced to 1 microwatt",
    "DecibelVolt": "dBV, referenced to 1 volt RMS",
    "DecibelMicrovolt": "dBµV, referenced to 1 microvolt RMS",
    "DecibelUnloaded": "dBu, referenced to √0.6 volts RMS",
    "DecibelSoundPressureLevel": "dB SPL, referenced to 20 micropascals RMS",
    "BelSoundPressureLevel": "bels SPL, referenced to 20 micropascals RMS",
    "MilesPerUSGallon": "miles per U.S. gallon",
    "MilesPerImperialGallon": "miles per imperial gallon",
    "LiterPer100Kilometers": "liters per 100 kilometers",
    "One": "a unitless ratio",
}

# Center these temperature formulas on their exact shared anchor.
TEMPERATURE_FORMULAS = {
    "C_TO_F": "value / Units::detail::fahrenheitStep + 32.0",
    "F_TO_C": "(value - 32.0) * Units::detail::fahrenheitStep",
    "C_TO_K": "value + Units::detail::celsiusZero",
    "K_TO_C": "value - Units::detail::celsiusZero",
    "F_TO_K": "(value - 32.0) * Units::detail::fahrenheitStep + Units::detail::celsiusZero",
    "K_TO_F": "(value - Units::detail::celsiusZero) / Units::detail::fahrenheitStep + 32.0",
}

SPECIAL = (
    ("HZ_TO_VACUUM_WAVELENGTH_M", "Convert hertz to vacuum wavelength in meters.",
     "Units::detail::speedOfLight / value"),
    ("VACUUM_WAVELENGTH_M_TO_HZ", "Convert vacuum wavelength in meters to hertz.",
     "Units::detail::speedOfLight / value"),
    ("HZ_TO_PHOTON_EV", "Convert photon frequency in hertz to photon energy in electronvolts.",
     "value * (Units::detail::planck / Units::detail::electronVolt)"),
    ("PHOTON_EV_TO_HZ", "Convert photon energy in electronvolts to photon frequency in hertz.",
     "value * (Units::detail::electronVolt / Units::detail::planck)"),
    ("VACUUM_WAVELENGTH_NM_TO_PHOTON_EV",
     "Convert vacuum wavelength in nanometers to photon energy in electronvolts.",
     "(Units::detail::speedOfLight * Units::detail::planck / (1e-9 * Units::detail::electronVolt)) / value"),
    ("PHOTON_EV_TO_VACUUM_WAVELENGTH_NM",
     "Convert photon energy in electronvolts to vacuum wavelength in nanometers.",
     "VACUUM_WAVELENGTH_NM_TO_PHOTON_EV(value)"),
    ("W_TO_DBW", "Convert watts to dBW referenced to 1 watt.",
     "10 * Units::detail::log10Direct(value)"),
    ("DBW_TO_W", "Convert dBW referenced to 1 watt to watts.",
     "Units::detail::pow10Direct(value / 10)"),
    ("W_TO_DBM", "Convert watts to dBm referenced to 1 milliwatt.", "W_TO_DBW(value) + 30"),
    ("DBM_TO_W", "Convert dBm referenced to 1 milliwatt to watts.", "DBW_TO_W(value - 30)"),
    ("MW_TO_DBM", "Convert milliwatts to dBm referenced to 1 milliwatt.", "W_TO_DBW(value)"),
    ("DBM_TO_MW", "Convert dBm referenced to 1 milliwatt to milliwatts.", "DBW_TO_W(value)"),
    ("W_TO_DBUW", "Convert watts to dBµW referenced to 1 microwatt.", "W_TO_DBW(value) + 60"),
    ("DBUW_TO_W", "Convert dBµW referenced to 1 microwatt to watts.", "DBW_TO_W(value - 60)"),
    ("V_TO_DBV", "Convert volts RMS to dBV referenced to 1 volt RMS.",
     "20 * Units::detail::log10Direct(value)"),
    ("DBV_TO_V", "Convert dBV referenced to 1 volt RMS to volts RMS.",
     "Units::detail::pow10Direct(value / 20)"),
    ("V_TO_DBU", "Convert volts RMS to dBu referenced to √0.6 volts RMS.",
     "DBV_TO_DBU(V_TO_DBV(value))"),
    ("DBU_TO_V", "Convert dBu referenced to √0.6 volts RMS to volts RMS.",
     "DBV_TO_V(DBU_TO_DBV(value))"),
    ("V_TO_DBUV", "Convert volts RMS to dBµV referenced to 1 microvolt RMS.",
     "V_TO_DBV(value) + 120"),
    ("DBUV_TO_V", "Convert dBµV referenced to 1 microvolt RMS to volts RMS.",
     "DBV_TO_V(value - 120)"),
    ("PA_TO_DB_SPL", "Convert RMS sound pressure in pascals to dB SPL referenced to 20 micropascals.",
     "20 * (Units::detail::log10Direct(value) - Units::detail::log10Direct(20e-6))"),
    ("DB_SPL_TO_PA", "Convert dB SPL referenced to 20 micropascals to RMS sound pressure in pascals.",
     "Units::detail::pow10Direct(value / 20 + Units::detail::log10Direct(20e-6))"),
    ("POWER_RATIO_TO_DB", "Convert a positive power ratio to decibels using 10 log10(ratio).",
     "10 * Units::detail::log10Direct(value)"),
    ("DB_TO_POWER_RATIO", "Convert a power ratio in decibels to an ordinary power ratio.",
     "Units::detail::pow10Direct(value / 10)"),
    ("AMPLITUDE_RATIO_TO_DB", "Convert a positive amplitude ratio to decibels using 20 log10(ratio).",
     "20 * Units::detail::log10Direct(value)"),
    ("DB_TO_AMPLITUDE_RATIO", "Convert an amplitude ratio in decibels to an ordinary amplitude ratio.",
     "Units::detail::pow10Direct(value / 20)"),
    ("NEPER_TO_DB", "Convert an amplitude ratio in nepers to decibels.",
     "value * (20 / Units::detail::logTen)"),
    ("DB_TO_NEPER", "Convert an amplitude ratio in decibels to nepers.",
     "value * (Units::detail::logTen / 20)"),
    ("HYDROGEN_ACTIVITY_TO_PH", "Convert positive dimensionless hydrogen-ion activity to pH.",
     "-Units::detail::log10Direct(value)"),
    ("PH_TO_HYDROGEN_ACTIVITY", "Convert pH to dimensionless hydrogen-ion activity.",
     "Units::detail::pow10Direct(-value)"),
    ("TRANSMITTANCE_TO_OPTICAL_DENSITY", "Convert fractional transmittance to base-10 optical density.",
     "-Units::detail::log10Direct(value)"),
    ("OPTICAL_DENSITY_TO_TRANSMITTANCE", "Convert base-10 optical density to fractional transmittance.",
     "Units::detail::pow10Direct(-value)"),
    ("FREQUENCY_RATIO_TO_CENTS", "Convert a positive frequency ratio to a musical interval in cents.",
     "1200 * Units::detail::log10Direct(value) / (Units::detail::logTwo / Units::detail::logTen)"),
    ("CENTS_TO_FREQUENCY_RATIO", "Convert a musical interval in cents to a frequency ratio.",
     "Units::detail::exp2Direct(value / 1200)"),
)


def label(name):
    if name in LABELS:
        return LABELS[name]
    words = re.findall(r"[A-Z]+(?=[A-Z][a-z]|[0-9]|$)|[A-Z]?[a-z]+|[0-9]+", name)
    abbreviations = {"US": "U.S.", "TNT": "TNT", "NATO": "NATO", "IT": "IT"}
    return " ".join(abbreviations.get(word, word.lower()) for word in words)


def add_standard_compounds(groups):
    length = {token: name for token, name, *_ in groups["Length"][3]}
    for category, exponent in (("Speed", 1), ("Acceleration", 2)):
        rows = groups[category][3]
        tokens = {row[0] for row in rows} | ALIASES.keys()
        for token in ("MM", "CM", "DM", "M", "KM", "IN", "FT", "Y", "MI"):
            for period, factor in (("S", None), ("HR", "detail::hour")):
                suffix = "" if exponent == 1 else "2"
                abbreviation = f"{token}_PER_{period}{suffix}"
                if abbreviation in tokens:
                    continue
                name = length[token] + ("PerSecond" if factor is None else "PerHour")
                if exponent == 2:
                    name += "Squared"
                scale = f"{length[token]}.scale"
                if factor is not None:
                    scale += f" / {factor}" if exponent == 1 else f" / ({factor} * {factor})"
                rows.append((abbreviation, name, scale, "0"))


def generate():
    groups = {title: (title, dimensions, kind, list(rows))
              for title, dimensions, kind, rows in GROUPS}
    add_standard_compounds(groups)
    header = [
        "#pragma once", "", "// Generated by tools/generate_direct.py.",
        '#include "UnitsDetail.h"', "", "/** @file Units.h",
        " *  @brief Direct compile-time unit definitions, factors, and conversion functions.",
        " */", "", "namespace Units {", "",
        "/** @name Decimal and binary prefixes", " *  @{", " */",
    ]
    for name, scale in PREFIXES:
        header.extend([f"/// @brief {name} multiplier ({scale}).",
                       f"constexpr double {name} = {scale};"])
    header.append("/** @} */")
    definitions = {}
    identifiers = set()
    functions = {}
    transforms = []
    constants = []

    def add_function(name, description, expression):
        assert name not in functions, name
        functions[name] = (description, expression)

    def scaled_pair(left, right):
        left_name, _ = definitions[left]
        right_name, _ = definitions[right]
        name = f"{left}_TO_{right}"
        if name == "DEG_TO_RAD":
            name = "DEGREES_TO_RADIANS"
        elif name == "RAD_TO_DEG":
            name = "RADIANS_TO_DEGREES"
        comment = f"Convert a value from {label(left_name)} to {label(right_name)}."
        if left_name == right_name:
            add_function(name, f"Return a value in {label(left_name)} unchanged.", "value")
            return
        if name in TEMPERATURE_FORMULAS:
            add_function(name, comment, TEMPERATURE_FORMULAS[name])
            return
        transforms.append(f"constexpr auto {name} = transform({left_name}, {right_name});")
        add_function(name, comment, f"UNITS_APPLY_FIXED(value, {name})")

    def reciprocal_pair(name, left, right, description):
        source, _ = definitions[left]
        destination, _ = definitions[right]
        expression = f"(1.0 / (Units::{source}.scale * Units::{destination}.scale)) / value"
        add_function(name, description, expression)

    for title, dimensions, kind, rows in groups.values():
        header.extend(["", f"/** @name {title}", " *  @{", " */"])
        dims = ", ".join(map(str, dimensions))
        for token, name, scale, offset in rows:
            assert name not in identifiers and token not in definitions, (title, name, token)
            identifiers.add(name)
            definitions[token] = (name, title)
            header.extend([f"/// @brief Compile-time unit definition for {label(name)}.",
                           f"constexpr Unit {name}{{{scale}, {offset}, {{{dims}}}, Kind::{kind}}};"])
        header.append("/** @} */")
    for alias, original in ALIASES.items():
        assert alias not in definitions
        definitions[alias] = definitions[original]

    tokens_by_title = {
        title: [token for token, (_name, group_title) in definitions.items() if title == group_title]
        for title in groups
    }
    for index, (title, dimensions, kind, _rows) in enumerate(groups.values()):
        tokens = tokens_by_title[title]
        for left, right in itertools.product(tokens, repeat=2):
            scaled_pair(left, right)
        for other_title, other_dims, other_kind, _ in list(groups.values())[index + 1:]:
            if ((dimensions, kind) != (other_dims, other_kind)
                    and not (dimensions == other_dims and {kind, other_kind} == {"Linear", "AbsorbedDose"})
                    and {title, other_title} != {"Angular rate", "Cyclic frequency"}):
                continue
            for left, right in itertools.product(tokens, tokens_by_title[other_title]):
                scaled_pair(left, right)
                scaled_pair(right, left)

    reciprocal_families = (
        ("Fuel economy as distance per volume", "Fuel consumption as volume per distance",
         "fuel economy", "fuel consumption"),
        ("Density", "Specific volume", "mass density", "specific volume"),
        ("Resistance", "Conductance", "electrical resistance", "electrical conductance"),
        ("Thermal resistance", "Thermal conductance", "thermal resistance", "thermal conductance"),
        ("Capacitance", "Elastance", "capacitance", "elastance"),
    )
    for left_group, right_group, left_quantity, right_quantity in reciprocal_families:
        for left, right in itertools.product(tokens_by_title[left_group], tokens_by_title[right_group]):
            source = label(definitions[left][0])
            destination = label(definitions[right][0])
            reciprocal_pair(f"{left}_TO_{right}", left, right,
                            f"Convert {left_quantity} in {source} to {right_quantity} in {destination}.")
            reciprocal_pair(f"{right}_TO_{left}", right, left,
                            f"Convert {right_quantity} in {destination} to {left_quantity} in {source}.")
    for left, right in itertools.product(tokens_by_title["Time"], tokens_by_title["Cyclic frequency"]):
        period = label(definitions[left][0])
        frequency = label(definitions[right][0])
        reciprocal_pair(f"PERIOD_{left}_TO_{right}", left, right,
                        f"Convert a period in {period} to cyclic frequency in {frequency}.")
        reciprocal_pair(f"{right}_TO_PERIOD_{left}", right, left,
                        f"Convert cyclic frequency in {frequency} to a period in {period}.")
    for name, description, expression in SPECIAL:
        add_function(name, description, expression)

    for family in FACTORS:
        for left, right in itertools.permutations(family.split(), 2):
            left_name = definitions[left][0]
            right_name = definitions[right][0]
            constants.extend([
                f"/// @brief Multiply {label(left_name)} by this factor to get {label(right_name)}.",
                f"constexpr double {left}2{right} = "
                f"Units::detail::referenceScale(Units::{left_name}, Units::{right_name}) / "
                f"Units::detail::referenceScale(Units::{right_name}, Units::{left_name});",
            ])

    header.extend(["", "/// @cond UNITS_INTERNAL", "namespace detail {"])
    header.extend(transforms)
    header.extend([
        "}  // namespace detail", "/// @endcond", "", "}  // namespace Units", "",
        "/** @name Conversion factors", " *  @{", " */",
        *constants, "/** @} */", "", "/// @cond UNITS_INTERNAL",
        "#define UNITS_APPLY_FIXED(value, name) \\",
        "    Units::detail::apply(value, Units::detail::name.first, \\",
        "                         Units::detail::name.second, Units::detail::name.offset)",
        "/// @endcond", "",
    ])
    special_names = [name for name, _, _ in SPECIAL]
    for name in itertools.chain(sorted(functions.keys() - set(special_names)), special_names):
        description, expression = functions[name]
        header.extend([f"/// @brief {description}",
                       f"constexpr double {name}(double value) {{ return {expression}; }}", ""])
    header.extend(["#undef UNITS_APPLY_FIXED", ""])
    print(f"{len(identifiers)} named units, {len(functions)} documented conversion functions, "
          f"and {len(constants) // 2} factors")
    return "\n".join(header)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify the generated header is current")
    args = parser.parse_args()
    output = generate().encode("utf-8")
    path = SRC / "Units.h"
    if args.check:
        if not path.exists() or path.read_bytes() != output:
            parser.exit(1, f"{path.name} needs regeneration\n")
    else:
        path.write_bytes(output)


if __name__ == "__main__":
    main()
