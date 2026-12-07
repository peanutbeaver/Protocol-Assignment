# Binary Protocol with `struct`

A short Python exercise in reading and writing fixed-size binary records with the `struct` module, the same technique network protocols use to turn data into bytes and back.

The script does two things:

1. **Unpack:** reads four binary files and decodes the first record of each into Python values.
2. **Pack:** encodes four sets of values into bytes and prints the raw result.

---

## How it works

```mermaid
flowchart LR
    Files[Binary files] -- unpack --> Values[Python values]
    Values2[Python values] -- pack --> Bytes[Bytes]
```

`struct` uses a format string to describe a record's layout, for example `'i f ?'` means *integer, float, boolean*. The same format string decodes bytes into values (`unpack`) and encodes values into bytes (`pack`).

---

## Requirements

- Python 3
- No external libraries (standard library only)

---

## Usage

```bash
python3 client.py <file1> <file2> <file3> <file4>
```

Example:

```bash
python3 client.py db1.bin db2.bin db3.bin db4.bin
```

---

## Part 1: Unpacking

Each input file is read with its own format, and the first record is printed.

| File | Format | Fields |
|---|---|---|
| `file1` | `i f ?` | integer, float, bool |
| `file2` | `? c 9s` | bool, char, 9-byte string |
| `file3` | `9s f i` | 9-byte string, float, integer |
| `file4` | `? i c` | bool, integer, char |

The output is one tuple per file, for example `(35, 37.29999923706055, True)`.

## Part 2: Packing

These values are packed and printed as bytes:

| Format | Values |
|---|---|
| `11s i ?` | `"elso"`, `89`, `True` |
| `f ? c` | `92.5`, `False`, `'X'` |
| `i 9s f` | `80`, `"masodik"`, `99.9` |
| `c i 12s` | `'Z'`, `111`, `"harmadik"` |

Output:

```
b'elso\x00\x00\x00\x00\x00\x00\x00\x00Y\x00\x00\x00\x01'
b'\x00\x00\xb9B\x00X'
b'P\x00\x00\x00masodik\x00\x00\x00\x00\x00\xcd\xcc\xc7B'
b'Z\x00\x00\x00o\x00\x00\x00harmadik\x00\x00\x00\x00'
```

Strings shorter than their declared length are padded with `\x00`. The extra zero bytes between fields are alignment padding, which `struct` adds by default in native mode.

---

## Project structure

```
.
├── client.py   # Unpacks the input files and packs the sample values
└── README.md
```

---

## About

Built as a course assignment for **Telecommunication Networks** at Eötvös Loránd University (ELTE), Budapest.
