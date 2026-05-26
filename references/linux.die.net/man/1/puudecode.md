---
title: puudecode(1) - Linux man page
source: "https://linux.die.net/man/1/puudecode"
---

# puudecode(1) - Linux man page

## Name

```
puudecode - perl replacement for uudecode
```

## Synopsis

```
puudecode inputfile
```

## Description

Uudecode reads a uuencoded inputfile and writes the decoded string to the file named in the uuencoded string. It changes the permissions to the mode given in the uuencoded string.

## Bugs

This implementation is much slower than most uudecode programs written in C. Its primary intention is to allow quick testing of the underlying Convert::UU module.

## See Also

**[puuencode](https://linux.die.net/man/1/puuencode)** (1), *Convert::UU* (3)

## Author

Andreas Koenig <[andreas.koenig@anima.de](mailto:andreas.koenig@anima.de)>