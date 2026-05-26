---
title: tiffscanlinesize(3) - Linux man page
source: "https://linux.die.net/man/3/tiffscanlinesize"
---

# tiffscanlinesize(3) - Linux man page

## Name

TIFFScanlineSize, TIFFRasterScanlineSize, - return the size of various items associated with an open TIFF file

## Synopsis

```
#include <tiffio.h>
tsize_t TIFFRasterScanlineSize(TIFF* tif)
tsize_t TIFFScanlineSize(TIFF* tif)
```

## Description

*TIFFScanlineSize* returns the size in bytes of a row of data as it would be returned in a call to *TIFFReadScanline* , or as it would be expected in a call to *TIFFWriteScanline* .

*TIFFRasterScanlineSize* returns the size in bytes of a complete decoded and packed raster scanline. Note that this value may be different from the value returned by *TIFFScanlineSize* if data is stored as separate planes.

## Diagnostics

None.

## See Also

**libtiff** (3T), **TIFFOpen** (3T), **TIFFReadScanline** (3T)