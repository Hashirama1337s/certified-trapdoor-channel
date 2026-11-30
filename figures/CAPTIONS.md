# Figures: captions and sources

Moki & Julio (AI-assisted) · version 1.0

## In plain words

The front-page picture, `gap_history.svg`, is drawn by `figures/make_figures.py` from files in this repository. This
page says what it shows and where every plotted or printed number comes from. No number is typed into the plot by hand.
The version 1.0 figure, `gap_history.png` (drawn by `code/figure/make_gap_history.py` from values rounded outward to
seven digits), is kept unchanged.

## Figure: `gap_history.svg`

- **Point:** the proven interval for the trapdoor capacity shrank from 0.085 wide to 3.6e-5 wide.
- **Caption (README):** The width of the proven interval for the capacity C (certified ceiling minus certified floor),
  on a log scale, at four stages: the best published rigorous interval (0.5 < C ≤ log2(3/2)), our first certified floor
  and ceiling (sealed tests LB1 and UB1), the order-9 floor with the first order-15 ceiling, and this release
  (0.57493196741521 ≤ C ≤ 0.574968285761). Labels are the widths rounded up to four significant digits. The floor and
  ceiling of this release are drawn as one width, not as a location: nothing here says where C lies inside the interval.
- **Alt text:** Line chart on a log scale: the width of the proven interval for the trapdoor capacity falls from 0.08497
  (published) to 0.001104, then 4.119e-5, and 3.632e-5 in this release.
- **Sources:**
  - Published interval: floor 0.5 from the row "Published, rigorous" of the Results table in `PAPER.md`; ceiling
    log2(3/2), evaluated by the script.
  - First certified floor and ceiling: `bars/RESULT-LB1.md` ("certified lower endpoint 0.574129234755855") and
    `bars/RESULT-UB1.md` ("upper endpoint 0.575232734723357").
  - Order-9 floor and first order-15 ceiling: `bars/RESULT-LB4.md` ("Interval with REFEREE-UB3: 0.57492740773047 <= C
    <= 0.574968594275").
  - This release: `transcripts/floor-lb5/cert_fL6_10_8_6_N24_nb15_lead.log` ("CERTIFIED LOWER ENDPOINT") and
    `transcripts/push1/p3_verify.out` ("claimed_rho_upper = 0.574968285761: PASS").
  - Labels 0.08497, 0.001104, 4.119e-5 and 3.632e-5: the four widths, rounded up to four significant digits by the
    script. Caption numbers 0.085 and 3.6e-5 (in "Point") are these widths rounded to two digits.
