---
title: raw2nist(1) - Linux man page
source: "https://linux.die.net/man/1/raw2nist"
---

# raw2nist(1) - Linux man page

## Name

```
raw2nist.sh - convert raw speech data to NIST Sphere format file
```

## Synopsis

```
raw2nist.sh  { infile | - } outfile
```

## Description

**Raw2nist** converts raw speech data to NIST Sphere format by first running ***[h_add](https://linux.die.net/man/1/h_add)** (1)* , passing its first two arguments. If any other arguments appear on the command line, they are assumed to be options to *h_edit* . Therefore that program is run with those arguments followed by *outfile* .

## Examples

**raw2nist.sh r1 r1.wav -Sdatabase_id=xyz -Isample_count=16000**

: converts raw file *r1* to NIST Sphere file *r1.wav* , adding string field *database_id* and integer field *sample_count* .

## See Also

**[h_add](https://linux.die.net/man/1/h_add)** (1), **h_edit** (3)

## Notes

Should have been called *raw2sphere* , but that name is too long for DOS.

## Author

Stan Janet ([stan@jaguar.ncsl.nist.gov](mailto:stan@jaguar.ncsl.nist.gov))