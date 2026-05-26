---
title: auconvertshorttodata(3) - Linux man page
source: "https://linux.die.net/man/3/auconvertshorttodata"
---

# auconvertshorttodata(3) - Linux man page

## **Name**

**AuConvertShortToData** - convert signed short integers to the specified format.

## **Synopsis**

#include <audio/audiolib.h>

int **AuConvertShortToData** ( *format* , *num_bytes* , *data* )  
int *format* ;

int *num_bytes* ;

**AuPointer** *data* ;

## **Arguments**

*format*
: Specifies the format to convert to. Currently, the following data formats are defined: **AuFormatULAW8** , **AuFormatLinearUnsigned8** , **AuFormatLinearSigned8** , **AuFormatLinearSigned16MSB** , **AuFormatLinearUnsigned16MSB** , **AuFormatSignedLinear16LSB** , and **AuFormatLinearUnsigned16LSB** .

*num_bytes*
: Specifies the number of bytes of data.

*data*
: Specifies the data to convert.

## **Description**

**AuConvertShortToData** converts *num_bytes* of *data* from signed short integer to *format* , returning 0 if successful, or -1 if *format* isn't valid.

## **See Also**

**AuConvertDataToShort** .

audiolib - **Network Audio System** C Language Interface