# Cloud water and the climate of the Open Moon under full light

12 December 2026 · [Joint particle transport](open_moon_transport.md) · [Global reference run](settled_climate.md)

## Condensate at each level

In the 300 K marine atmosphere adjusted with joint particle transport, the cloud water
supplied to the radiation calculation averaged 62.31 g/m² over days 770–830.
With cloud fraction interpolated from Cloud Model 1 (CM1), the original ExoPlaSim
height profile put 25.46 g/m² in the column. Estimating the loss of vapor as cloudy
air rises through each layer raised the prediction to 44.14 g/m². The change improved
the vertical distribution most in two regions. In the lower atmosphere, where pressure
exceeds 70% of surface pressure, the new estimate recovered most of the missing
condensate. Higher up, where temperatures fell below 250.16 K, the estimate rose from
11.43 to 22.75 g/m² against 34.39 g/m² in CM1.

### Predicted source and fitted retention

The [calculation](../worldlab/cloud_water.py) estimates in-cloud condensate for
radiation. It uses layer temperature \(T\), specific humidity \(q\), cloud fraction
\(c\), central pressure \(p\) and pressure thickness \(\Delta p\). Given the
[earlier mixed-phase law](open_moon_trials.md), the frozen fraction \(f\) is one
below 250.16 K and zero above 273.16 K. Between them it is
\(1-[(T-250.16)/23]^2\). The same fraction weights two saturation vapor pressures
with constant latent heats of 2.500 and 2.834 MJ/kg. For either latent heat \(L_i\),
the vapor pressure is \(611.2\exp[(L_i/R_v)(1/273.16-1/T)]\) Pa. The mixture
\(e_s\) is capped at half the layer pressure. With \(\epsilon=R_d/R_v\),
\(q_s=\epsilon e_s/[p-(1-\epsilon)e_s]\) and \(L=(2.500+0.334f)\) MJ/kg,
the dilute saturated ascent approximation gives

\[
 A=\frac{d\ln T}{d\ln p}\simeq
 \frac{R_d+Lq_s/T}{c_p+L^2q_s/(R_v T^2)},\qquad
 S=q_s\max\left(0,\frac{L A}{R_vT}-1\right)
       \frac{\Delta p}{p}\min(1,q/q_s).
\]

Here \(R_d=288.37672092\), \(R_v=461.5\) and \(c_p=1004\) J/(kg K),
with \(L\) in J/kg in the calculation. The expression for \(S\) approximates
the pressure derivative of saturation humidity with a local, phase-weighted latent
heat. It omits the derivative of the phase weights. The humidity term reduces the
source in an unsaturated grid box. A fitted fraction \(r(T,c)\) represents the
combined effects of entrainment, export and precipitation on the part remaining
in the layer. The cloudy part contains \(rS\) kg/kg and the grid mean path is
\(1000 c r S \Delta p/g\) g/m². This diagnosis has no separate prognostic budget
for falling particles or imported water.

### Calibration and evaluation

For each paired column I distributed CM1's liquid, cloud ice and optically adjusted
snow paths across 15 pressure layers in proportion to the pressure overlap. Within
a coarse layer the union of the cloudy samples along each spectral ray gives a second
measure of cover, the fraction of rays that encounter condensate. I averaged the
solar and infrared measurements of path and ray coverage. Temperature, vapor and
cloud fraction for calibration come from the solar profiles, interpolated in log
pressure. The two radiation calculations use their respective profiles.

The calibration sample contains 30,720 columns from twelve alternating ten-day
intervals, beginning with days 410–420 and ending with days 630–640 of the CM1
run with joint advection and mixing. In layers with positive interpolated cover,
I accumulated the measured grid mean path and the potential path
\(1000 S \Delta p/g\) weighted by the fraction of rays with cloud. I assigned each
observation to the nearest bin in temperature and interpolated cover, smoothed
the sums separately with Gaussian widths of 5 K and 0.14 in cover, and divided the
path sum by the potential sum, with a maximum fraction of one. The resulting
[table](../validation/open_moon_cloud_column.dat) spans fractions of 0.00022 to 0.378.
The 112,410 layers with
positive interpolated cover spanned 172.03–292.06 K. Outside that range the table
depends on smoothing and at its edges on constant extrapolation.

A ray can cross cloud in a layer whose interpolated cover at the midpoint is zero.
For the comparison with measured cloudy area alone, `extend_clear=True` evaluates
the conditional amount at the zero-cover bin even in those layers. Ordinary
predictions assign them zero path.

I compared widths, humidity weighting and the two definitions of cloudy area during
days 710–770. Fitting to interpolated cover also in the denominator reduced the sum
of absolute mean profile errors from 18.08 to 10.26 g/m² at the selected widths,
but more than doubled the layer error with CM1 ray coverage supplied, from
44.19 to 98.81 g/m². I kept the ray-weighted fit to separate the estimate of
in-cloud water from the error in cloud occurrence. The 5 K width equals the bin
spacing. The humidity factor makes the source vanish in dry air. Neither radiation
errors nor a desired global temperature entered the numerical fit.

Days 770–830 supplied 15,360 paired columns for evaluation and days 830–840 another
2,560. These intervals were reserved for the water estimate. They also entered
the [previous particle study](open_moon_transport.md), which supplied the frozen
mass and inverse-radius moments from 7,680 calibration profiles. Consecutive blocks
sample the same weather sequence. CM1 supplies a numerical reference for this test.

| Water path, days 770–830, g/m² | CM1 | Original | Ascent estimate |
|---|---:|---:|---:|
| Whole column | 62.31 | 25.46 | 44.14 |
| Pressure above 70% of surface pressure | 12.01 | 1.14 | 10.39 |
| Temperatures below 250.16 K | 34.39 | 11.43 | 22.75 |
| Temperatures at least 273.16 K | 14.28 | 1.39 | 12.72 |
| Sum of absolute biases across 15 layers | — | 40.28 | 19.80 |
| Mean absolute whole-column error | — | 46.54 | 37.05 |
| Mean of the sum of absolute layer errors | — | 53.84 | 46.48 |

The pressure and temperature selections overlap. The sum of absolute layer biases
decreased in each of the six ten-day blocks. Replacing interpolated cover with
the measured cloudy fraction of rays in the area integral raised the new prediction
to 54.86 g/m². That substitution isolates an effect of area weighting while retaining
the interpolated cover in the prediction of in-cloud amount.

### Effect on radiation

In the [column calculation](open_moon_transport.md#radiation-on-the-same-columns),
each cloud effect is the difference between cloudy and clear net downward flux at
the top of the atmosphere. CM1's mean effects were −30.85 W/m² in sunlight and
+39.86 W/m² in the infrared. The comparison keeps the same interpolated cloud
fraction in four treatments. The original treatment uses an ice threshold of
235.15 K. The particle change combines the mixed-phase law with separate optical
areas for cloud ice and snow.

| Treatment, days 770–830 | Solar absolute error | Infrared absolute error | Net absolute error | Net bias |
|---|---:|---:|---:|---:|
| Original | 44.09 | 52.30 | 24.49 | +11.62 |
| Phase and size | 21.70 | 24.93 | 10.84 | +4.42 |
| Water amount alone | 42.74 | 42.77 | 18.84 | +1.29 |
| Phase, size and water amount | 19.97 | 23.73 | 12.58 | +6.99 |

Entries are means in W/m². Solar and infrared errors were added for each column
before taking absolute values for the net error. With phase and size changed, the
mean biases were +2.40 and +2.02 W/m². Changing water amount as well moved those
biases to −1.62 and +8.62 W/m². The mean absolute error of the sum increased
in each ten-day block, even though the individual bands improved over the full
interval. Days 830–840 gave net absolute errors of 10.55 and 12.13 W/m² in the same
order. The [global experiment](../../models/exoplasim/README.md#coupled-cloud-columns-under-full-light-optional-study-after-both-patch-27-and-the-phase-trial) therefore tests those two treatments
separately.
