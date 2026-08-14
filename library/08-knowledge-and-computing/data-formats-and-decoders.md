# Data formats and reference decoders

## Canonical package

Every release should include:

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

## Format policy

Prefer UTF-8 plain text, Markdown, line-oriented records, CSV, JSON, lossless images, raw audio with printed parameters, and PDF/A when page layout matters. Include specifications and test vectors. Convenience archives may be compressed, but the critical explanation of how to decompress and interpret them must also exist in plain text.

## Decoder policy

The reference decoder should be short, deterministic, dependency-light, and accompanied by:

- pseudocode;
- sample input;
- expected output;
- character and byte mapping;
- file length rules;
- error behavior;
- a build and run procedure;
- a second independent implementation when practical.

## Verification

Build the decoder from source on a clean machine, run the test vectors, compare outputs with the printed expected results, and record software version and platform. A decoder is evidence of reproducibility, not a guarantee of future compatibility.

