# ISO 12219-4 / ISO 12219-7 – Component Chamber and Odour Test Results JSON Subschema according to VDA 231-301

🔗 This subschema is part of the VDA 231-301 open JSON standard ecosystem ➡ https://github.com/VDA231-301

> **Status: DRAFT v0.1.0 – for review by the VDA project group. Not released.**
> Released versions are published exclusively in the [schemas repository](https://github.com/VDA231-301/schemas).

## Purpose and Scope

This repository provides a specific JSON subschema for the digital exchange of test results obtained with

- **ISO 12219-4:2013** – Interior air of road vehicles – Part 4: Method for the determination of the emissions of volatile organic compounds from vehicle interior parts and materials – Small chamber method
- **ISO 12219-7:2017** – Interior air of road vehicles – Part 7: Odour determination in interior air of road vehicles and test chamber air of trim components by olfactory measurements

Both tests are usually carried out together on the same chamber loading. The subschema therefore covers **both tests in one test report**: a report validates against this subschema only if it contains a test series for ISO 12219-4 **and** a test series for ISO 12219-7.

The subschema is a specialised extension of the generic VDA 231-301 JSON schema **v3.0.0**.

## Position within VDA 231-301

- The generic schema defines the common structure for digital test reports.
- This subschema specifies the data elements required to represent component chamber and odour test results.
- The VOC screening table uses the same column structure as the VDA 278 subschema, so both evaluations can be processed in the same way.

## Relation to the Test Methods

⚠️ **Important clarification:** This repository does not describe the test procedures of ISO 12219-4 or ISO 12219-7. It does not define sampling, test execution, evaluation rules or limit values. It provides a technical data structure only for representing the results in digital form.

The authoritative test methods are published by ISO and the national standardisation bodies.

## Content Overview

| Area | Representation |
|---|---|
| Matching | `Topics` must contain one `TestSeries` with `TestType` *Small chamber method* (ISO 12219, part 4, issue 2013-04) and one with `TestType` *Odour determination* (ISO 12219, part 7, issue 2017-02) |
| Chamber conditions | Once per topic in `Topic.AdditionalInformation` (`Designation`: *Chamber conditions*) |
| Air samples | One `TestExecution` per tube/cartridge; sampling volume, flow, duration, sorbent and analysis date in `TestParameters` |
| VOC screening (mandatory) | `ArraySpec`/`ArrayValue` with 12 columns, identical to VDA 278; column 9 = concentration as toluene equivalent |
| Target substances | One `SingleResultPoint` per substance; CAS number and substance name as `BusinessKeys`; limit of determination per point |
| Carbonyls (mandatory) | Target substance execution |
| FID values | mgC\*m^-3 mandatory, ppm optional |
| Odour assessment | One `TestExecution`, at least 5 pseudonymised panel members (rating 1–6, decimals allowed) |
| Final odour rating | `ConsolidatedCharacteristicValue` with `Aggregation`; excluded panel members are not listed in `SingleResultIDs` |
| Optional OEM01 tables | Complete company-specific substance lists and odour pole list, checked by CAS number / pole name |

## Modelling Rules

- **Below limit of determination:** `Value` = `null` **and** `LimitOfDetermination` is mandatory. Substances that were not measured are omitted.
- **Units** use the character set of the generic schema, e.g. `µg*m^-3`, `mgC*m^-3`, `m^3`, `m^2*m^-3`.
- **CAS numbers** must follow the format `nnnnnnn-nn-n` without leading or trailing whitespace. Take them from verified sources.
- **m,p-Xylene** is reported as a sum under the CAS number of m-xylene (108-38-3).
- **No personal data of panel members:** panel members are pseudonymised (`Panel member` = 1, 2, …).

Further details: [docs/design-decisions.md](docs/design-decisions.md)

## Files

| File | Content |
|---|---|
| `VDA_231-301_ISO_12219-4-7_2013-04_2017-02.schema.json` | Subschema |
| `VDA_231-301_ISO_12219-4-7_2013-04_2017-02.example.json` | Example test report (fictitious values) |
| `docs/design-decisions.md` | Modelling decisions and open points |
| `tools/validate.py` | Local validation script |

## Validation

Documents should always be validated against both the subschema and the generic schema.

```bash
pip install jsonschema referencing
python tools/validate.py VDA_231-301_ISO_12219-4-7_2013-04_2017-02.example.json
```

## Contributing

Questions and proposals are welcome as GitHub issues. New subschemas and changes are reviewed by the VDA project group before release.

## License

MIT – see [LICENSE](LICENSE).
