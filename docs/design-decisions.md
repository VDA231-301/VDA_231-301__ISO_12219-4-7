# Design Decisions – ISO 12219-4/-7 Subschema (Draft v0.1.0)

| No. | Topic | Decision |
|---|---|---|
| 1 | Scope | One combined subschema; both topics are mandatory (`allOf` with two `contains`) |
| 2 | Coverage | ISO 12219-4 and ISO 12219-7 only; ISO 12219-6 and VDA 276-3 are not covered |
| 3 | Target substances | The subschema prescribes the structure only. Complete company-specific lists are optional OEM01 tables, checked for completeness by CAS number; order is irrelevant |
| 4 | Below LoD | `Value = null` + `LimitOfDetermination` (enforced by `if/then`). Substances not measured are omitted |
| 5 | FID | mgC\*m^-3 mandatory, ppm optional |
| 6a | TestType | `Small chamber method` / `Odour determination` |
| 6b | Specification.Type | Required, no fixed value |
| 6c | Issue date | Fixed per `const`: ISO issue `2013-04` / `2017-02` |
| 7a | Panel members | Pseudonymised, one execution, at least 5 ratings |
| 7b | Ratings | Decimal numbers 1–6, no rounding rule; the calculation is stated in `Aggregation` |
| 7c | Evaluation method | Attribute `Odour evaluation method` is mandatory |
| 7d | Odour poles | General structure; optional OEM01 list with 25 poles |
| 7e | Exclusion / repetition | Laboratory decision; exclusion is shown only via `SingleResultIDs` of the final rating |
| 8a | Air samples | One `TestExecution` per tube/cartridge |
| 8b | Chamber conditions | Once per topic in `AdditionalInformation` |
| A | Substance results | `SingleResultPoint` per substance with CAS and name as `BusinessKeys` |
| C | Concentration / emission rate | Concentration mandatory, area-specific emission rate optional |
| D | VOC screening | Mandatory; identical 12-column structure as VDA 278; column 9 as toluene equivalent; unsupplied values are `null` |

## Execution designations

The `Designation` of a `TestExecution` determines which rules apply:

| Designation | Rules |
|---|---|
| starts with `VOC screening` | Screening table (at least one required) |
| `Carbonyls` or `OEM01 Aldehydes and ketones` | Target substances (at least one required) |
| starts with `OEM01 ` | Target substances; complete OEM01 list |
| `FID` | FID values |
| `Odour panel assessment` | Odour ratings |

## Open points

1. Meaning of `Specification.Type` (AP GitHub).
2. English names of the OEM01 odour poles – check against ISO 12219-7 Annex D.
3. ISO and DIN editions of ISO 12219-7 differ in the panel exclusion rule (more than one vs. more than two panel members).
4. Conspicuous CAS numbers in the standard tables – verify before use.
5. Validate against the published generic schema v3.0.0 before release.
