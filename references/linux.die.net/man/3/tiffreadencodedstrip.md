---
title: tiffreadencodedstrip(3) - Linux man page
source: "https://linux.die.net/man/3/tiffreadencodedstrip"
---

# tiffreadencodedstrip(3) - Linux man page

## Name

TIFFReadEncodedStrip - read and decode a strip of data from an open TIFF file

## Synopsis

**#include <tiffio.h>  
tsize_t TIFFReadEncodedStrip(TIFF* tif, tstrip_t strip, tdata_t buf, tsize_t size)**

## Description

Read the specified strip of data and place up to *size* bytes of decompressed information in the (user supplied) data buffer.

## Notes

The value of *strip* is a ''raw strip number.'' That is, the caller must take into account whether or not the data are organized in separate planes ( *PlanarConfiguration* =2). To read a full strip of data the data buffer should typically be at least as large as the number returned by **TIFFStripSize** (3T).

The library attempts to hide bit- and byte-ordering differences between the image and the native machine by converting data to the native machine order. Bit reversal is done if the *FillOrder* tag is opposite to the native machine bit order. 16- and 32-bit samples are automatically byte-swapped if the file was written with a byte order opposite to the native machine byte order,

## Return Values

The actual number of bytes of data that were placed in *buf* is returned; *TIFFReadEncodedStrip* returns -1 if an error was encountered.

## Diagnostics

All error messages are directed to the **TIFFError** (3T) routine.

## See Also

**libtiff** (3T), **TIFFOpen** (3T), **TIFFReadRawStrip** (3T), **TIFFReadScanline** (3T)