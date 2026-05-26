---
title: h_add(1) - Linux man page
source: "https://linux.die.net/man/1/h_add"
---

# h_add(1) - Linux man page

## Name

```
h_add - add an empty NIST Sphere header to raw speech data
```

## Synopsis

```
h_add  [-vh] { infile | - } { outfile | - }
```

## Description

**H_add** adds an empty NIST Sphere header to raw speech data. The option -v shows the sphere library version. The option -h shows the command usage.

## Examples

**h_add r.dat f.wav**

: adds an empty NIST Sphere header to the raw speech data in *r.dat* , storing the output in *f.wav* .

## See Also

**[raw2nist](https://linux.die.net/man/1/raw2nist)** (1)

## Author

Stan Janet ([stan@jaguar.ncsl.nist.gov](mailto:stan@jaguar.ncsl.nist.gov))