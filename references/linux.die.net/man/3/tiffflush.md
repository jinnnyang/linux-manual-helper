---
title: tiffflush(3) - Linux man page
source: "https://linux.die.net/man/3/tiffflush"
---

# tiffflush(3) - Linux man page

## Name

TIFFFlush, TIFFFlushData - flush pending writes to an open TIFF file

## Synopsis

**#include <tiffio.h>  
int TIFFFlush(TIFF* tif)  
int TIFFFlushData(TIFF* tif)**

## Description

*TIFFFlush* causes any pending writes for the specified file (including writes for the current directory) to be done. In normal operation this call is never needed- the library automatically does any flushing required.

*TIFFFlushData* flushes any pending image data for the specified file to be written out; directory-related data are not flushed. In normal operation this call is never needed- the library automatically does any flushing required.

## Return Values

0 is returned if an error is encountered, otherwise 1 is returned.

## Diagnostics

All error messages are directed to the **TIFFError** (3T) routine.

## See Also

**libtiff** (3T), **TIFFOpen** (3T), **TIFFWriteEncodedStrip** (3T), **TIFFWriteEncodedTile** (3T), **TIFFWriteRawStrip** (3T), **TIFFWriteRawTile** (3T), **TIFFWriteScanline** (3T), **TIFFWriteTile** (3T)