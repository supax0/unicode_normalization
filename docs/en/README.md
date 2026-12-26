<div align="center">

<img src="https://raw.githubusercontent.com/sultan-language/sultanc-vscode/main/icons/sultanc-logo.svg" alt="SultanC" width="80">

# unicode_normalization

**One spelling for the same text**

<img src="https://img.shields.io/badge/license-MIT%20and%20Unicode--3.0-blue" alt="MIT and Unicode-3.0">

[العربية](../../README.md) · **English**

</div>

Unicode can spell one letter in several ways: a letter and its mark as two characters, or as one composed character. This package turns text into a single form, so it can be compared and searched. The data is Unicode 18.0.

## Features

- The four forms: NFC, NFD, NFKC and NFKD (UAX #15)
- Normalizes UTF-8 text or a vector of code points
- The combining class of any character
- Composes and decomposes Hangul syllables
- Passes every case of the official Unicode test file

## Installation

With [Supax](https://github.com/sultan-language/supax), in the project's directory:

```sh
supax add unicode_normalization
```

## Modules

| Module | Arabic name | Contents |
|---|---|---|
| `unicode_normalization` | `تطبيع_يونيكود` | The four forms, and the combining class |
| `unicode_normalization.normalize` | `تطبيع_يونيكود.تطبيع` | Composing and decomposing one character |
| `unicode_normalization.decompose` | `تطبيع_يونيكود.تفكيك` | Decomposing a sequence and ordering its marks |
| `unicode_normalization.recompose` | `تطبيع_يونيكود.تركيب` | Composing a decomposed sequence |

## Notes

- Text is never normalized implicitly; the program asks for it.
- NFKC and NFKD lose differences of appearance, so they are not for storing the original text.

## License

The code is under [MIT](../../LICENSE); the tables and the test files from Unicode are under [Unicode-3.0](../../LICENSE-UNICODE).
