# Authenticity, provenance, and manifests

Integrity and authenticity are different.

- **Integrity:** the copy still matches its recorded bytes.
- **Authenticity:** the copy is plausibly the intended source and has a traceable history.

## Required metadata for every external item

- title and description;
- publisher or creator;
- source URL;
- exact file URL when available;
- version or publication date;
- download date;
- file size;
- format and required reader;
- license and attribution requirements;
- SHA-256 or stronger hash;
- signature or signed release information where available;
- curator notes and known limitations.

## Release manifest

The release manifest must exist in plain text and in the digital package. It should name every file, its size, hash, role, license, and expected decoding path. A printed abbreviated manifest should accompany every physical cache.

## Trust model

Use several forms of evidence together:

- signed upstream releases;
- independent downloads;
- multiple custodians;
- matching hashes across caches;
- source citations;
- preserved revision history;
- explicit uncertainty and correction records.

Cryptographic signatures are valuable only when keys and trust context survive. They should supplement, not replace, independent custody and clear provenance.

