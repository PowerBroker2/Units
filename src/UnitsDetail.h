#pragma once

#include <float.h>
#include <math.h>

/** @file UnitsDetail.h
 *  @brief Compile-time building blocks for declaring a named direct conversion.
 */
namespace Units {

/** @brief Powers of meter, kilogram, second, ampere, kelvin, mole, candela, radian, and bit. */
struct Dimensions {
    int length, mass, time, current, temperature, amount, luminous, angle, information;

    /** @brief Construct powers in the order listed above. */
    constexpr Dimensions(int l = 0, int m = 0, int t = 0, int i = 0, int k = 0,
                         int n = 0, int j = 0, int a = 0, int b = 0)
        : length(l), mass(m), time(t), current(i), temperature(k), amount(n),
          luminous(j), angle(a), information(b) {}
};

/** @brief Distinguish quantities that need special compatibility or scale rules. */
enum class Kind { Linear, Temperature, TemperatureChange, Frequency, Activity, AbsorbedDose,
                  EquivalentDose, PowerLevel, VoltageLevel, SoundPressureLevel,
                  NoteInterval, DistancePerFuel, FuelPerDistance, ApparentPower, ReactivePower,
                  SymbolRate };

/** @brief A compile-time definition, with scale and origin in its reference unit. */
struct Unit {
    double scale;          /**< Reference units per unit. */
    double offset;         /**< Reference value at unit zero. */
    Dimensions dimensions; /**< Dimension powers. */
    Kind kind;             /**< Quantity semantics. */

    /** @brief Define a unit or create an invalid definition with scale zero. */
    constexpr Unit(double multiplier = 0, double origin = 0, Dimensions powers = {},
                   Kind quantity = Kind::Linear)
        : scale(multiplier), offset(origin), dimensions(powers), kind(quantity) {}
};

namespace detail {

// Coherent reference values shared by direct and typed conversions.
constexpr double pi = 3.141592653589793238462643383279502884;
constexpr double degree = pi / 180.0;
constexpr double revolution = 2.0 * pi;
constexpr double speedOfLight = 299792458.0;
constexpr double planck = 6.62607015e-34;
constexpr double electronVolt = 1.602176634e-19;
constexpr double inch = 0.0254;
constexpr double foot = 12.0 * inch;
constexpr double yard = 3.0 * foot;
constexpr double mile = 5280.0 * foot;
constexpr double nauticalMile = 1852.0;
constexpr double minute = 60.0;
constexpr double hour = 60.0 * minute;
constexpr double day = 24.0 * hour;
constexpr double pound = 0.45359237;
constexpr double ounce = pound / 16.0;
constexpr double gallonUS = 231.0 * inch * inch * inch;
constexpr double gallonImperial = 0.00454609;
constexpr double litre = 0.001;
constexpr double gravity = 9.80665;
constexpr double poundForce = pound * gravity;
constexpr double pascalsPerPsi = poundForce / (inch * inch);
constexpr double standardAtmosphere = 101325.0;
constexpr double pascalsPerTorr = standardAtmosphere / 760.0;
constexpr double pascalsPerMillimeterOfMercury = 133.322387415;
constexpr double teslasPerGauss = 1e-4;
constexpr double calorie = 4.184;
constexpr double btuIT = 1055.05585262;
constexpr double celsiusZero = 273.15;
constexpr double fahrenheitStep = 5.0 / 9.0;
constexpr double fahrenheitZero = celsiusZero - 32.0 * fahrenheitStep;


constexpr bool finite(double value) { return value >= -DBL_MAX && value <= DBL_MAX; }

constexpr bool equal(Dimensions a, Dimensions b) {
    return a.length == b.length && a.mass == b.mass && a.time == b.time &&
           a.current == b.current && a.temperature == b.temperature &&
           a.amount == b.amount && a.luminous == b.luminous &&
           a.angle == b.angle && a.information == b.information;
}

constexpr bool inRange(int value) { return value >= -64 && value <= 64; }

constexpr bool valid(Dimensions d) {
    return inRange(d.length) && inRange(d.mass) && inRange(d.time) && inRange(d.current) &&
           inRange(d.temperature) && inRange(d.amount) && inRange(d.luminous) &&
           inRange(d.angle) && inRange(d.information);
}

constexpr bool valid(Unit unit) {
    return unit.scale > 0 && finite(unit.scale) && finite(unit.offset) && valid(unit.dimensions);
}

constexpr bool productFits(double a, double b) { return b <= 1 || a <= DBL_MAX / b; }
constexpr bool quotientFits(double a, double b) { return b >= 1 || a <= DBL_MAX * b; }
constexpr bool compound(Unit unit) {
    return valid(unit) && unit.offset == 0 &&
           (unit.kind == Kind::Linear || unit.kind == Kind::Temperature ||
            unit.kind == Kind::TemperatureChange || unit.kind == Kind::Frequency ||
            unit.kind == Kind::Activity);
}

constexpr Dimensions sum(Dimensions a, Dimensions b, int sign) {
    return {a.length + sign * b.length, a.mass + sign * b.mass, a.time + sign * b.time,
            a.current + sign * b.current, a.temperature + sign * b.temperature,
            a.amount + sign * b.amount, a.luminous + sign * b.luminous,
            a.angle + sign * b.angle, a.information + sign * b.information};
}

constexpr Kind compoundKind(Dimensions d) {
    return equal(d, Dimensions{0, 0, 0, 0, 1}) ? Kind::TemperatureChange : Kind::Linear;
}

constexpr Unit composed(double scale, Dimensions d) {
    return valid(d) ? Unit{scale, 0, d, compoundKind(d)} : Unit{};
}

constexpr bool angularRate(Unit unit) {
    return unit.kind == Kind::Linear && equal(unit.dimensions, Dimensions{0, 0, -1, 0, 0, 0, 0, 1});
}

constexpr bool interchangeableWithLinear(Kind kind) {
    return kind == Kind::Frequency || kind == Kind::Activity || kind == Kind::AbsorbedDose;
}

constexpr bool compatible(Unit from, Unit to) {
    return valid(from) && valid(to) &&
           ((equal(from.dimensions, to.dimensions) &&
             (from.kind == to.kind ||
              ((interchangeableWithLinear(from.kind) && to.kind == Kind::Linear) ||
               (interchangeableWithLinear(to.kind) && from.kind == Kind::Linear)))) ||
            (from.kind == Kind::Frequency && angularRate(to)) ||
            (to.kind == Kind::Frequency && angularRate(from)));
}

constexpr bool reciprocal(Unit from, Unit to) {
    return valid(from) && valid(to) && from.offset == 0 && to.offset == 0 &&
           equal(from.dimensions, sum(Dimensions{}, to.dimensions, -1));
}

constexpr double referenceScale(Unit unit, Unit other) {
    return unit.kind == Kind::Frequency && angularRate(other) ?
               unit.scale * revolution : unit.scale;
}

// For an extreme ratio, preserve representable results by applying the two
// scales separately. Common unit pairs fold down to a single multiplication.
constexpr bool simpleRatio(double numerator, double denominator) {
    return quotientFits(numerator, denominator) &&
           numerator >= DBL_MIN * denominator;
}

struct Transform {
    double first;
    double second;
    double offset;
};

constexpr double apply(double value, double first, double second, double offset) {
    return offset == 0 ? (value * first) / second : (value * first) / second + offset;
}

// Keep both operations moving in the same direction for an extreme ratio.
// Otherwise an intermediate may overflow or underflow while the result fits.
constexpr Transform extremeTransform(double from, double to, double offset) {
    return from < 1 && to < 1 ?
               (from < to && from > 1.0 / DBL_MAX ? Transform{1, to / from, offset} :
                                                    Transform{from * DBL_MAX, to * DBL_MAX, offset}) :
           from > 1 && to > 1 ? Transform{1, to / from, offset} :
                                Transform{from, to, offset};
}

constexpr Transform transform(double from, double to, double offset) {
    return simpleRatio(from, to) ? Transform{from / to, 1, offset}
                                 : extremeTransform(from, to, offset);
}

constexpr Transform transform(Unit from, Unit to) {
    return transform(referenceScale(from, to), referenceScale(to, from),
                     (from.offset - to.offset) / to.scale);
}

constexpr double radixChunk = 4294967296.0; // 2^32
constexpr double logTwo = 0.693147180559945309417232121458176568;
constexpr double logTen = 2.302585092994045684017991454684364208;
constexpr double infinity = INFINITY;

constexpr double logSeries(double term, double ratio, int denominator) {
    return denominator == 37 ? 0 :
           term / denominator + logSeries(term * ratio, ratio, denominator + 2);
}

constexpr double logReduced(double fraction) {
    return 2 * logSeries(fraction, fraction * fraction, 1);
}

// Evaluate the logarithm after reducing into [1, 2), where the series
// converges rapidly. Large jumps also bound the recursion for subnormals.
constexpr double logPositive(double value, int exponent = 0) {
    return value >= radixChunk ? logPositive(value / radixChunk, exponent + 32) :
           value < 1.0 / radixChunk ? logPositive(value * radixChunk, exponent - 32) :
           value >= 2 ? logPositive(value / 2, exponent + 1) :
           value < 1 ? logPositive(value * 2, exponent - 1) :
                       exponent * logTwo + logReduced((value - 1) / (value + 1));
}

constexpr double log10Direct(double value) {
    return value > DBL_MAX ? infinity :
           value > 0 ? logPositive(value) / logTen :
           value == 0 ? -infinity : NAN;
}

constexpr int floorExponent(double value) {
    return static_cast<int>(value) - (value < static_cast<int>(value) ? 1 : 0);
}

constexpr double expSeries(double value, double term, int next) {
    return next == 19 ? term : term + expSeries(value, term * value / next, next + 1);
}

constexpr double scaleByTwo(double value, int exponent) {
    return exponent >= 32 ?
               (value > DBL_MAX / radixChunk ? infinity :
                                               scaleByTwo(value * radixChunk, exponent - 32)) :
           exponent <= -32 ? scaleByTwo(value / radixChunk, exponent + 32) :
           exponent > 0 ? (value > DBL_MAX / 2 ? infinity : scaleByTwo(value * 2, exponent - 1)) :
           exponent < 0 ? scaleByTwo(value / 2, exponent + 1) : value;
}

constexpr double expReduced(double value, int floor) {
    return scaleByTwo(expSeries((value - floor) * logTwo, 1, 1), floor);
}

constexpr double exp2Direct(double value) {
    return value != value ? NAN :
           value >= DBL_MAX_EXP ? infinity :
           value < DBL_MIN_EXP - DBL_MANT_DIG - 1 ? 0 :
                                                              expReduced(value, floorExponent(value));
}

constexpr double pow10Direct(double value) {
    return value >= DBL_MAX_EXP * (logTwo / logTen) ? infinity :
           value < (DBL_MIN_EXP - DBL_MANT_DIG - 1) * (logTwo / logTen) ? 0 :
           exp2Direct(value * (logTen / logTwo));
}

}  // namespace detail

/** @brief Multiply compatible zero-origin unit definitions to form a compound unit. */
constexpr Unit operator*(Unit a, Unit b) {
    return detail::compound(a) && detail::compound(b) && detail::productFits(a.scale, b.scale) ?
           detail::composed(a.scale * b.scale, detail::sum(a.dimensions, b.dimensions, 1)) : Unit{};
}

/** @brief Divide compatible zero-origin unit definitions to form a compound unit. */
constexpr Unit operator/(Unit a, Unit b) {
    return detail::compound(a) && detail::compound(b) && detail::quotientFits(a.scale, b.scale) ?
           detail::composed(a.scale / b.scale, detail::sum(a.dimensions, b.dimensions, -1)) : Unit{};
}

/** @brief Scale a unit definition by a positive multiplier while preserving its origin. */
constexpr Unit scaled(Unit unit, double multiplier) {
    return detail::valid(unit) && multiplier > 0 && detail::finite(multiplier) &&
           detail::productFits(unit.scale, multiplier) ?
           Unit{unit.scale * multiplier, unit.offset, unit.dimensions, unit.kind} : Unit{};
}

/** @brief Define a unit using a positive scale and an origin in reference units. */
constexpr Unit withOrigin(Unit reference, double multiplier, double origin) {
    return detail::valid(scaled(reference, multiplier)) && detail::finite(origin) ?
           Unit{reference.scale * multiplier, reference.offset + origin * reference.scale,
                reference.dimensions, reference.kind} : Unit{};
}

/** @brief Square a unit definition. */
constexpr Unit square(Unit unit) { return unit * unit; }

/** @brief Cube a unit definition. */
constexpr Unit cube(Unit unit) { return unit * unit * unit; }

/** @brief Raise a valid unit to an integer power between -64 and 64. */
constexpr Unit power(Unit unit, int exponent) {
    return exponent < -64 || exponent > 64 || !detail::valid(unit) ? Unit{} :
           exponent == 1 ? unit :
           !detail::compound(unit) ? Unit{} :
           exponent == 0 ? Unit{1} :
           exponent < 0 ? power(Unit{1} / unit, -exponent) :
           exponent % 2 == 0 ? power(unit * unit, exponent / 2) :
                               unit * power(unit * unit, exponent / 2);
}

}  // namespace Units

/**
 * @brief Declare a direct constexpr function for two constant unit definitions.
 * @param name Function name in the enclosing namespace.
 * @param from Source unit expression, evaluated at compile time.
 * @param to Destination unit expression, evaluated at compile time.
 */
#define UNITS_DEFINE_CONVERSION(name, from, to) \
    static_assert(::Units::detail::compatible((from), (to)), "Incompatible unit definitions"); \
    constexpr auto name##_units_transform = ::Units::detail::transform((from), (to)); \
    constexpr double name(double value) { \
        return ::Units::detail::apply(value, name##_units_transform.first, \
                                      name##_units_transform.second, name##_units_transform.offset); \
    }

/** @brief Declare a direct reciprocal conversion between inverse unit definitions. */
#define UNITS_DEFINE_RECIPROCAL(name, from, to) \
    static_assert(::Units::detail::reciprocal((from), (to)), "Units must be reciprocal"); \
    constexpr double name##_units_numerator = (1.0 / (from).scale) / (to).scale; \
    constexpr double name(double value) { return name##_units_numerator / value; }
