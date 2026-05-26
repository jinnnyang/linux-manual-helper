---
title: puuencode(1) - Linux man page
source: "https://linux.die.net/man/1/puuencode"
---

# puuencode(1) - Linux man page

## Name

```
puuencode - perl replacement for uuencode
```

## Synopsis

```
puuencode inputfile as_outputfile
```

## Description

Puuencode reads the inputfile and writes a printable version of it to STDOUT in uuencoded style. Nothing fancy, just a simple uuencode replacement.

## Bugs

This implementation is much slower than most uuencode programs written in C. Its primary intention is to allow quick testing of the underlying Convert::UU module.

## See Also

**[puudecode](https://linux.die.net/man/1/puudecode)** (1), *Convert::UU* (3)

## Author

Andreas Koenig <[andreas.koenig@mind.de](mailto:andreas.koenig@mind.de)>