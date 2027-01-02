# Materials Characterisation: Tensile Testing to Failure of Composite Laminates

Asset integrity depends on quantifying how a material fails and how widely its strength varies. This project covers the complete characterisation chain: specimen fabrication, tensile testing to failure on a universal testing machine, failure mode classification and Weibull strength statistics. Fibre-reinforced composites are also deployed in pipeline repair wraps and wear-resistant linings.

**`Composite Laminates` `Mechanical Testing` `Failure Analysis` `Weibull Statistics` `Vacuum Bagging` `Python`**

## Objective
Fabricate carbon and glass fibre laminate coupons by hand lay-up and vacuum bagging at the Materials Science Laboratory, Mahindra University, and benchmark their tensile properties by testing to failure on a universal testing machine.

## Methodology
- Laminated woven carbon (4 ply, 200 gsm) and woven glass (6 ply, 300 gsm) panels with epoxy on a waxed aluminium tool plate.
- Vacuum bagged the panels with peel ply, perforated release film and breather, followed by room-temperature cure and 60 °C post-cure.
- Determined fibre weight and volume fractions from dry fabric and cured panel mass.
- Sectioned 250 x 25 mm coupons with GFRP end tabs, and measured width and thickness at 3 stations per coupon.
- Tested 5 coupons of each material to failure on the UTM at 2 mm/min.
- Reduced the load-extension data in Python: machine compliance and toe correction, ultimate tensile strength, chord modulus, failure strain, Weibull modulus and failure mode classification.

## Procedure
1. Cut fabric plies, wax the tool plate, laminate plies with epoxy and consolidate to remove entrapped air.
2. Apply peel ply, release film and breather, seal the bag, draw vacuum and verify leak-tightness.
3. Cure, demould, weigh the panel, then section and tab the coupons.
4. Measure coupons, test on the UTM at 2 mm/min to failure and export load-extension data.


## Tools
Universal Testing Machine, vacuum pump, Python (NumPy, Pandas, Matplotlib)

## Results

| Laminate | Vf | UTS [MPa] | Modulus [GPa] | Failure strain [%] | Weibull modulus |
|----------|----|-----------|---------------|--------------------|-----------------|
| CFRP | 50.5% | 513 ± 21 | 48.2 ± 2.5 | 1.09 ± 0.04 | 24.4 |
| GFRP | 43.9% | 276 ± 4 | 19.1 ± 0.4 | 1.58 ± 0.04 | 67.0 |

- CFRP exhibits ~1.9x the strength and ~2.5x the stiffness of GFRP, with ~2.2x the specific strength.
- GFRP fails at higher strain with slight non-linearity prior to rupture.
- The majority of coupons failed within the gauge section (LGM / XGM). One of each material failed at the tab.

![Layup](layup_and_coupon.png)

## Files in This Folder

| File | Description |
|------|-------------|
| `results_summary.txt` | Fibre content, strength, modulus and Weibull results |
| `layup_and_coupon.png` | Lay-up and coupon schematic |

Raw load-extension data is not stored in this folder.

[Back to main portfolio](../README.md)
