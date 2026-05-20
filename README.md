# fsize-crc

A simple, fast Python CLI utility to scan a folder and list the size of each file and its CRC32 checksum.

## Features

- List file size in bytes.
- Calculate CRC32 checksum for each file.
- Optional recursive scanning.
- Designed for speed and extensibility.

## Installation

### From Source

You can install the utility in editable mode:

```bash
pip install -e .
```

This will install the `fsize-crc` command.

## Usage

Basic usage (scans the current directory):

```bash
fsize-crc
```

Scan a specific directory:

```bash
fsize-crc /path/to/directory
```

Scan recursively:

```bash
fsize-crc -r /path/to/directory
```

## Extensibility

The code is structured to be easily extendable. You can add more flags and features in `fsize_crc/cli.py`.
