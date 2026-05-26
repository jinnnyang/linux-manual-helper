---
title: anytoucd(1) - Linux man page
source: "https://linux.die.net/man/1/anytoucd"
---

# anytoucd(1) - Linux man page

## Name

anytoucd - filter to convert a geomview data file into a data file in the so-called 'ucd' (Unstructured Cell Data) format.

## Synopsis

anytoucd

## Description

Anytoucd reads a geom from standard in and outputs the equivalent ucd stream to standard out.

Anytoucd calls ***anytopl** (1)* before converting to ucd.

Full documentation for ucd format is available from AVS documentation in an appendix in the Developer's Guide.

## Bugs

Currently no support for vectors.

4D OOGL objects are not treated correctly currently.

## See Also

***[anytopl](https://linux.die.net/man/3/anytopl)** (3)* , ***[ucdtooff](https://linux.die.net/man/1/ucdtooff)** (1)*

## Author

```
Charlie Gunn
The Geometry Center
```