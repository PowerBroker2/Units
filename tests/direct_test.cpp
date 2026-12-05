#define DEG_TO_RAD 0.017453292519943295
#define RAD_TO_DEG 57.29577951308232
#include "Units.h"

#include <cmath>
#include <cstdio>
#include <limits>

UNITS_DEFINE_CONVERSION(MG_PER_FT3_TO_UG_PER_L,
                        Units::Milligram / Units::cube(Units::Foot),
                        Units::Microgram / Units::Liter)
UNITS_DEFINE_CONVERSION(ROBI_BYTES_TO_GIB,
                        Units::scaled(Units::Byte, Units::Robi), Units::Gibibyte)
UNITS_DEFINE_CONVERSION(EXAMPLE_HEIGHT_TO_M, Units::withOrigin(Units::Meter, 0.5, 100),
                        Units::Meter)
UNITS_DEFINE_CONVERSION(QUECTOMETER_TO_QUETTAMETER,
                        Units::scaled(Units::Meter, Units::Quecto),
                        Units::scaled(Units::Meter, Units::Quetta))
UNITS_DEFINE_RECIPROCAL(CUSTOM_PERIOD_MS_TO_HZ, Units::Millisecond, Units::Hertz)
constexpr double tiniest = std::numeric_limits<double>::denorm_min();
UNITS_DEFINE_CONVERSION(HALF_METER_TO_TINY, Units::scaled(Units::Meter, 0.5),
                        Units::scaled(Units::Meter, tiniest))
UNITS_DEFINE_CONVERSION(TINY_TO_HALF_METER, Units::scaled(Units::Meter, tiniest),
                        Units::scaled(Units::Meter, 0.5))
UNITS_DEFINE_CONVERSION(TWO_METER_TO_HUGE, Units::scaled(Units::Meter, 2.0),
                        Units::scaled(Units::Meter, DBL_MAX))

static_assert(FT_TO_IN(1) >= 11.9999999999 && FT_TO_IN(1) <= 12.0000000001,
              "direct length helper must be constexpr");
static_assert(F_TO_C(32) == 0, "direct temperature helper must be constexpr");
static_assert(G0_TO_M_PER_S2(1) == 9.80665, "standard gravity is exact");
static_assert(ATM_TO_TORR(1) == 760, "pressure helpers must be constexpr");
static_assert(DEG_TO_RAD > 0 && RAD_TO_DEG > 0, "Arduino angle macros remain usable");
static_assert(NMI_TO_UM(1) == 1852000000, "generated conversion is constexpr");
static_assert(ROBI_BYTES_TO_GIB(1) == 1152921504606846976.0, "binary prefix composition");
static_assert(EXAMPLE_HEIGHT_TO_M(8) == 104, "user-defined offset conversion");
static_assert(CUSTOM_PERIOD_MS_TO_HZ(100) == 10, "user-defined reciprocal conversion");
static_assert(KM_PER_L_TO_L_PER_100KM(25) == 4, "constexpr reciprocal conversion");
static_assert(CENTS_TO_FREQUENCY_RATIO(1200) == 2, "constexpr exponential conversion");
static_assert(W_TO_DBM(1) == 30, "constexpr logarithmic conversion");
static_assert(FT_TO_FT(15) == 15, "identity conversion");
static_assert(MPS_TO_M_PER_S(15) == 15, "alternate spelling resolves to the same unit");
static_assert(QIB_TO_RIB(1) == 1024, "largest IEC binary units");
static_assert(PERIOD_MS_TO_HZ(100) == 10, "named period conversion");
static_assert(OHM_TO_SIEMENS(4) == 0.25, "resistance to conductance");
static_assert(KG_PER_M3_TO_L_PER_KG(1000) == 1, "density to specific volume");

bool near(double value, double expected) {
    return std::fabs(value - expected) <= 1e-11 * std::fmax(1.0, std::fabs(expected));
}

bool verifyNonlinear() {
    for (int exponent = -300; exponent <= 300; ++exponent) {
        const double db = (exponent + 0.125) * 10;
        const double expected = std::pow(10.0, db / 10);
        const double watts = DBW_TO_W(db);
        if (!(std::fabs(watts / expected - 1) < 5e-13 &&
              std::fabs(W_TO_DBW(expected) - db) < 4e-12)) {
            std::fprintf(stderr, "Incorrect logarithmic conversion at %.17g dBW\n", db);
            return false;
        }
    }
    return near(DBM_TO_W(30), 1) && near(W_TO_DBM(0.001), 0) &&
           near(PA_TO_DB_SPL(20e-6), 0) && near(DB_SPL_TO_PA(0), 20e-6) &&
           near(DBU_TO_DBV(0), -2.218487496163563) &&
           near(DBU_TO_V(0), std::sqrt(0.6)) &&
           near(NEPER_TO_DB(1), 8.685889638065037) &&
           near(TRANSMITTANCE_TO_OPTICAL_DENSITY(0.001), 3) &&
           near(PH_TO_HYDROGEN_ACTIVITY(7) / 1e-7, 1) &&
           near(VACUUM_WAVELENGTH_NM_TO_PHOTON_EV(500), 2.479683968664005) &&
           near(PHOTON_EV_TO_HZ(HZ_TO_PHOTON_EV(1e12)), 1e12) &&
           near(HYDROGEN_ACTIVITY_TO_PH(1e-7), 7) &&
           std::isinf(W_TO_DBW(0)) && W_TO_DBW(0) < 0 &&
           std::isnan(W_TO_DBW(-1)) && std::isinf(DBW_TO_W(DBL_MAX)) &&
           DBW_TO_W(-DBL_MAX) == 0;
}

int main() {
    volatile double sample = 90;
    int readings = 1;
    return near(DEG_PER_S_TO_RAD_PER_S(sample), 1.5707963267948966) &&
           near(RADIANS_TO_DEGREES(DEGREES_TO_RADIANS(90)), 90) &&
           near(RPM_TO_HZ(120), 2) &&
           near(RPM_TO_RAD_PER_S(60), 6.283185307179586) &&
           near(PSI_TO_KPA(1), 6.89475729316836) &&
           near(ATM_TO_HPA(1), 1013.25) &&
           near(MPH_TO_KPH(65), 104.60736) &&
           near(KNOT_TO_MPS(1), 0.5144444444444445) &&
           near(GAUSS_TO_UT(1), 100) &&
           near(IMP_GAL_TO_L(1), 4.54609) &&
           near(GL_PER_HR_TO_L_PER_S(3600), 3.785411784) &&
           near(NMI_TO_SURVEY_FT(1), 6076.103333333333) &&
           near(TROY_OZ_TO_G(1), 31.1034768) &&
           near(FT2_TO_ACRE(43560), 1) &&
           near(US_BUSHEL_TO_US_DRY_QT(1), 32) &&
           near(C_PER_KG_TO_ROENTGEN(2.58e-4), 1) &&
           near(KG_PER_M3_TO_MG_PER_L(1), 1000) &&
           near(MG_PER_FT3_TO_UG_PER_L(1), 35.31466672148859) &&
           near(R_TO_F(491.67), 32) &&
           near(CENTIPOISE_TO_PA_S(1), 0.001) &&
           near(MPG_US_TO_L_PER_100KM(30), 7.840486111111111) &&
           near(MPG_IMP_TO_US_GAL_PER_100MI(25), 4.80379970202) &&
           near(QUECTOMETER_TO_QUETTAMETER(1e30) / 1e-30, 1) &&
           near(HALF_METER_TO_TINY(tiniest), 0.5) &&
           near(TINY_TO_HALF_METER(DBL_MAX) / (DBL_MAX * tiniest * 2), 1) &&
           near(TWO_METER_TO_HUGE(DBL_MAX), 2) &&
           near(FT_TO_M(readings++), 0.3048) && readings == 2 &&
           verifyNonlinear() ? 0 : 1;
}
