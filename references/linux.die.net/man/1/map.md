---
title: "map(1): utility to map texts from/to unicode - Linux man page"
source: "https://linux.die.net/man/1/map"
---

# map(1) - Linux man page

## Name

map - An utility to map texts from and to unicode

## Synopsis

```
map - recode from and to various character sets.
      Reads from STDIN, writes to STDOUT.
usage: map [--from cset] [--to cset] < input.txt > output.txt

from s  Encoding of input files (default "ISO-8859-1")
list    Lists available character sets and their alias names.
to   s  Encoding of output files (default "ISO-8859-1")
```

## Description

Maps text from one character set representation to another. This work is actually long time very well done by "recode", but unfortunately recode does not support Unicode and eastern asia character sets. But, if you have pure 8 bit things to do, recode will still be the best solution.

Examples:

Conversion from ISO-8859-1 to Unicode:

```
map --to unicode < iso-8859-1.txt > unicode.txt
```

Conversion from GB2312 to CP936:

```
map --from cp936 --to GB2312 < gb2312.txt > cp936.txt
```

Conversion from CP850 to Unicode:

```
map --from cp850 --to unicode < cp850.txt > unicode.txt
```

## See Also

**[recode](https://linux.die.net/man/1/recode)** (1), *Unicode::Map* (3), *Unicode::Map8* (3), *Unicode::String* (3)

## Author

Martin Schwartz < *[martin@nacho.de](mailto:martin@nacho.de)* >.

## Referenced By

**[enconv](https://linux.die.net/man/1/enconv)** (1), **[ncl_ardbpa](https://linux.die.net/man/3/ncl_ardbpa)** (3), **[ncl_ardrln](https://linux.die.net/man/3/ncl_ardrln)** (3), **[ncl_aredam](https://linux.die.net/man/3/ncl_aredam)** (3), **[ncl_argtai](https://linux.die.net/man/3/ncl_argtai)** (3), **[ncl_arinam](https://linux.die.net/man/3/ncl_arinam)** (3), **[ncl_armvam](https://linux.die.net/man/3/ncl_armvam)** (3), **[ncl_arpram](https://linux.die.net/man/3/ncl_arpram)** (3), **[ncl_arscam](https://linux.die.net/man/3/ncl_arscam)** (3)