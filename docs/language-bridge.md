# Language bridge and Rosetta Primer

The archive must remain interpretable even if no future reader speaks a current language.

## Semantic ladder

The Primer should progress from the most concrete layer to the most abstract:

1. orientation: front, back, top, sequence, warning, example, unknown;
2. physical objects: sphere, cube, rod, vessel, water, plant, person, tool;
3. counting: one object, two objects, repeated marks, zero, grouping;
4. numbers: tally, positional notation, binary, decimal, fractions, approximation;
5. geometry: line, angle, grid, distance, area, volume, direction;
6. measurement: comparison, reference, tolerance, calibration, uncertainty;
7. actions: hold, cut, heat, cool, mix, wait, observe, record, stop;
8. grammar: subject, action, object, time order, condition, prohibition, question;
9. vocabulary: parallel translations in several current languages;
10. technical content: principles, parts, procedures, tests, maintenance, and substitutions.

## Physical anchors

Use durable, inert reference objects where possible:

- counters for quantity;
- a straightedge and right-angle block;
- rods divided into repeated intervals;
- geometric solids;
- a balance diagram and reference masses;
- diagrams of water, heat, light, plants, tools, and people.

Objects are semantic anchors, not universal standards. Every physical reference must include duplicate comparison marks and a calibration explanation.

## Pictogram rules

Never assume a single pictogram is universal. Introduce every important symbol with:

1. an object or action;
2. a drawing;
3. a repeated symbol;
4. a non-example or contrast;
5. a simple sentence;
6. a second context;
7. translations and ambiguity notes.

Use distinct symbols for “is,” “means,” “example,” “not,” “unknown,” “approximately,” “measured,” and “reported.” This prevents a future reader from confusing an illustration with a claim.

## Modern-language modules

Include line-numbered translations in a geographically and script-diverse set of languages chosen by the archive custodians. Each module should record the language variety, source, date, script, transliteration, pronunciation notes, controlled vocabulary, grammar, false friends, and ambiguity warnings.

The translations are a bridge, not the foundation. The physical and numerical layers must still work if all current languages are lost.

## Worked decoding exercises

At minimum, include:

- three rows of four counters showing `3 x 4 = 12`;
- a length measurement with an explicit tolerance;
- a map with a coordinate grid;
- a conditional instruction;
- a scientific observation separated from its interpretation;
- a failure example showing how uncertainty is marked.

## Self-describing digital package

Use a simple directory with repeated headers and printed specifications:

```text
00_READ_FIRST.txt
01_SYMBOLS.txt
02_NUMBERS.csv
03_GEOMETRY.csv
04_LANGUAGES/
05_WORKED_EXAMPLES/
06_DATA/
07_IMAGES_RAW/
08_AUDIO_RAW/
09_REFERENCE_DECODER/
MANIFEST.txt
CHECKSUMS.txt
PROVENANCE.txt
```

The canonical package should include plain text, structured text, raw image/audio specifications, decoder pseudocode, test vectors, file lengths, checksums, and license information. Convenience formats may be added, but must not be the only copies.

