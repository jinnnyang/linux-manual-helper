---
title: pct2rgb(1) - Linux man page
source: "https://linux.die.net/man/1/pct2rgb"
---

# pct2rgb(1) - Linux man page

## Name

pct2rgb - pct2rgb.py Convert an 8bit paletted image to 24bit RGB

## Synopsis

```
pct2rgb.py [-of format] [-b band] source_file dest_file
```

## Description

This utility will convert a pseudocolor band on the input file into an output RGB file of the desired format.

**-of** *format* **:**
: Format to generated (defaults to GeoTIFF).

**-b** *band* **:**
: Band to convert to RGB, defaults to 1.

*source_file* **:**
: The input file.

*dest_file* **:**
: The output RGB file that will be created.

NOTE: pct2rgb.py is a Python script, and will only work if GDAL was built with Python support.

The new '-expand rgb|rgba' option of gdal_translate obsoletes that utility.

## Authors

Frank Warmerdam <[warmerdam@pobox.com](mailto:warmerdam@pobox.com)>, Silke Reimer <[silke@intevation.de](mailto:silke@intevation.de)>