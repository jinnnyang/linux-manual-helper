---
title: nearblack(1) - Linux man page
source: "https://linux.die.net/man/1/nearblack"
---

# nearblack(1) - Linux man page

## Name

nearblack - nearblack convert nearly black/white borders to black

## Synopsis

```
nearblack [-white] [-near dist] [-nb non_black_pixels]
          [-o outfile] infile
```

## Description

This utility will scan an image and try to set all pixels that are nearly black (or nearly white) around the collar to exactly black (or white). This is often used to 'fix up' lossy compressed airphotos so that color pixels can be treated as transparent when mosaicing.

**-o** *outfile* **:**
: The name of the output file to be created. Newly created files are currently always created with the HFA driver (Erdas Imagine - .img)

**-white:**
: Search for nearly white (255) pixels instead of nearly black pixels.

**-near** *dist* **:**
: Select how far from black (or white) the pixel values can be and still considered near black (white). Defaults to 15.

**-nb** *non_black_pixels* **:**
: number of non-black pixels that can be encountered before the giving up search inwards. Defaults to 2.

*infile* **:**
: The input file. Any GDAL supported format, any number of bands, normally 8bit Byte bands.

The algorithm processes the image one scanline at a time. A scan 'in' is done from either end setting pixels to black (white) until at least 'non_black_pixels' pixels that are more than 'dist' gray levels away from black (white) have been encountered at which point the scan stops. The nearly black (white) pixels are set to black (white). The algorithm also scans from top to bottom and from bottom to top to identify indentations in the top or bottom.

The processing is all done in 8bit (Bytes).

If the output file is omitted, the processed results will be written back to the input file - which must support update.

## Authors

Frank Warmerdam <[warmerdam@pobox.com](mailto:warmerdam@pobox.com)>