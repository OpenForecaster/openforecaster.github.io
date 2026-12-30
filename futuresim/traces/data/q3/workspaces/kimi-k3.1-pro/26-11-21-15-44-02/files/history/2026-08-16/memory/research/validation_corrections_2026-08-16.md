# August 16 validation corrections

1. **Scoped builder type error:** `set(...) <= current` attempted to compare a set directly with a dictionary and stopped before writing evidence. Corrected it to `set(...) <= set(current)`. The three evidence files then actually wrote, sports 2/global 9/upcoming 1, all active and exactly unchanged.
2. **Headline/body assertion mismatch:** the Japan inflation full-body checker mistakenly required "stays below BOJ target" as a body substring although that was headline wording. It stopped on the sixth item before writing a PASS. Replaced it with actual body phrases "core inflation" and "consumer inflation to accelerate"; the corrected six-body inspection passed without claiming an actual Q2 GDP release.
3. **Technical checks not semantic proof:** the full June trade/inflation reports remain baselines, not an actual Q2 release. The hockey schedule proves future fixtures remain, not who leads or wins. No completed result was inferred from a date.
4. **Publication-date/body-count classification:** the first open report counted four current-scope bodies and two historical baseline bodies rather than three bodies published August 16 and three historical bodies. It thus implicitly treated the August 11 hockey schedule as current while counting only the two Japan articles as historical. Before raw-file closure, `validate_sources_2026_08_16.py` now explicitly derives 3/3 from dates, preserves interim hash `7d37bc8f984cca5e20071572b099323e234a71084ff47c2ccba78bad4f269dee`, and writes the corrected report. The entire typed verifier was also rerun—not just its counter—and preserves interim typed hash `5e5d688bcbf75768017137fbcaa6dce9014e55666e4066e001c338d1d5fd1bae`. The checkpoint manifest was aligned with its actual semantic and calibration companion documents. This classification correction changed no forecast, receipt, source body or historical file.
5. **Guard source/hash URL mismatch:** the first run of the not-yet-successful closure guard paired the q845687 thin-abstract body hash with the separate Florida early-voting video URL. It correctly stopped before writing a closure report. The hash identified `https://www.cbsnews.com/miami/video/alex-vindman-calls-for-answers-from-ashley-moody/`, which is a current-scope q845687 citation. The guard now matches the correct source, asserts that it belongs to that question's source array and retains the separate short metadata-only Florida video classification. No forecast, source content or resolved file changed.

No numerical forecast, receipt, prior-day file or historical closure was edited for these fixes. Normal merge had zero reviewed deltas and zero actual receipts, without a no-harness bypass. No empty ledger was manufactured. The independent typed report is a program check, not an invented external-agent report.

Current validated hashes:
- registry `772642aa141a7a47823a9b882383fdc96540c5180e91f7bcf33983f1eafec6e0`
- sports evidence `ea0c82e35d4daa7966287a9791bd8cfd5815e5f73fcb3e39110baf2293e2269f`
- global evidence `b4b3ca3507299c1f0423371c544f693eda43936b4a636e68c3c7ac95bbc1829e`
- upcoming evidence `b3cf4358a9b087f41bb6e6e0fbba71e4edf0c17b0934628bfabb5730fe720ced`
- corrected key-body report `81c3384b507431832add54a9d4012cd9cd6c17ec0b478e68c75b938f589b2e7b`
- availability report `40b5727ae51b07b2ceb5c72637a083f6698021a192a4b386fc807fff56e26d0c`
- corrected independent typed report `590a7d630ea4c87ba03c323dc0c8880c45dc2cb3ce289894d5c8563aa3fe74c6`

These are preclosure corrections of current research documents, transparently retaining the interim hashes. They do not authorize overwriting any raw-file closure PASS. The fresh closure and independent hash authentication remain pending.
