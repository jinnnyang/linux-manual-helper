---
title: "mimeencode(1): encode file - Linux man page"
source: "https://linux.die.net/man/1/mimeencode"
---

# mimeencode(1) - Linux man page

## Name

mimeencode - encode a file

## Synopsis

```
mimeencode
    Give usage.

mimeencode [-d] encoding <infile >outfile
    Encode/decode stdin to stdout.
```

## Description

Encode (or, with -d, decode) stdin with the given encoding, writing results to stdout.

This does not do MIME parsing; it merely exercises the decoder modules.

## Author

Eryq, [eryq@zeegee.com](mailto:eryq@zeegee.com)