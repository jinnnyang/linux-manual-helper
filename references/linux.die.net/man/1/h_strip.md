---
title: h_strip(1) - Linux man page
source: "https://linux.die.net/man/1/h_strip"
---

# h_strip(1) - Linux man page

## Name

```
h_strip - strip header Sphere-format speech file headers
```

## Synopsis

```
h_strip  { - | infile } { - | outfile }
```

## Description

Sphere file headers can be removed using the utility *h_strip* . The Sphere file is read from the standard input if argument one is a dash, otherwise it is read from the file specified by argument one. The speech samples are written to the standard output if the second argument is a dash, otherwise they are written to the file specified by the argument two.

## Exit Status

Zero if the header is removed successfully, non-zero otherwise

## Examples

**h_strip foo.wav foo.dat**

## Author

Stan Janet ([stan@jaguar.ncsl.nist.gov](mailto:stan@jaguar.ncsl.nist.gov))