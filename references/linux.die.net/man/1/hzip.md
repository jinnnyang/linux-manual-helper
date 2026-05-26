---
title: "hzip(1): compress/encrypt dictionary files - Linux man page"
source: "https://linux.die.net/man/1/hzip"
---

# hzip(1) - Linux man page

## Name

hunzip - compress and encrypt dictionary files

## Synopsis

hzip [-h] [-P password] [ **file** (s)]

## Description

*hunzip* is a small utility for text file compression and encryption, especially for sorted dictionaries. "hunspell filename" creates the compressed file "filename.hz" without removing the original file.

The compression algorithm uses 16-bit Huffman encoding and line-oriented prefix-suffix compression. It has good compression ratio for huge sorted word lists.

## Options

**-h**

Display short help description.

**-P**

Encrypted compression by an arbitrary length password.

## See Also

**hzip (1), **[hunspell](https://linux.die.net/man/1/hunspell)** (1)**

## Author

László Németh.