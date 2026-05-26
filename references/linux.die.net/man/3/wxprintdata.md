---
title: wxprintdata(3) - Linux man page
source: "https://linux.die.net/man/3/wxprintdata"
---

# wxprintdata(3) - Linux man page

## Name

wxPrintData - See external documentation: wxPrintData.

## Description

See external documentation: wxPrintData.

## Data Types

> *wxPrintData()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxPrintData()

> See external documentation.

new(PrintData::wxPrintData()) -> wxPrintData()

> See external documentation.

getCollate(This::wxPrintData()) -> bool()

> See external documentation.

getBin(This::wxPrintData()) -> WxPrintBin

> Types:
> : 
>   WxPrintBin = integer()

> See external documentation.  
> WxPrintBin is one of ?wxPRINTBIN_DEFAULT | ?wxPRINTBIN_ONLYONE | ?wxPRINTBIN_LOWER | ?wxPRINTBIN_MIDDLE | ?wxPRINTBIN_MANUAL | ?wxPRINTBIN_ENVELOPE | ?wxPRINTBIN_ENVMANUAL | ?wxPRINTBIN_AUTO | ?wxPRINTBIN_TRACTOR | ?wxPRINTBIN_SMALLFMT | ?wxPRINTBIN_LARGEFMT | ?wxPRINTBIN_LARGECAPACITY | ?wxPRINTBIN_CASSETTE | ?wxPRINTBIN_FORMSOURCE | ?wxPRINTBIN_USER

getColour(This::wxPrintData()) -> bool()

> See external documentation.

getDuplex(This::wxPrintData()) -> WxDuplexMode

> Types:
> : 
>   WxDuplexMode = integer()

> See external documentation.  
> WxDuplexMode is one of ?wxDUPLEX_SIMPLEX | ?wxDUPLEX_HORIZONTAL | ?wxDUPLEX_VERTICAL

getNoCopies(This::wxPrintData()) -> integer()

> See external documentation.

getOrientation(This::wxPrintData()) -> integer()

> See external documentation.

getPaperId(This::wxPrintData()) -> integer()

> See external documentation.

getPrinterName(This::wxPrintData()) -> string()

> See external documentation.

getQuality(This::wxPrintData()) -> integer()

> See external documentation.

isOk(This::wxPrintData()) -> bool()

> See external documentation.

setBin(This::wxPrintData(), Bin::WxPrintBin) -> ok

> Types:
> : 
>   WxPrintBin = integer()

> See external documentation.  
> WxPrintBin is one of ?wxPRINTBIN_DEFAULT | ?wxPRINTBIN_ONLYONE | ?wxPRINTBIN_LOWER | ?wxPRINTBIN_MIDDLE | ?wxPRINTBIN_MANUAL | ?wxPRINTBIN_ENVELOPE | ?wxPRINTBIN_ENVMANUAL | ?wxPRINTBIN_AUTO | ?wxPRINTBIN_TRACTOR | ?wxPRINTBIN_SMALLFMT | ?wxPRINTBIN_LARGEFMT | ?wxPRINTBIN_LARGECAPACITY | ?wxPRINTBIN_CASSETTE | ?wxPRINTBIN_FORMSOURCE | ?wxPRINTBIN_USER

setCollate(This::wxPrintData(), Flag::bool()) -> ok

> See external documentation.

setColour(This::wxPrintData(), Colour::bool()) -> ok

> See external documentation.

setDuplex(This::wxPrintData(), Duplex::WxDuplexMode) -> ok

> Types:
> : 
>   WxDuplexMode = integer()

> See external documentation.  
> WxDuplexMode is one of ?wxDUPLEX_SIMPLEX | ?wxDUPLEX_HORIZONTAL | ?wxDUPLEX_VERTICAL

setNoCopies(This::wxPrintData(), V::integer()) -> ok

> See external documentation.

setOrientation(This::wxPrintData(), Orient::integer()) -> ok

> See external documentation.

setPaperId(This::wxPrintData(), SizeId::integer()) -> ok

> See external documentation.

setPrinterName(This::wxPrintData(), Name::string()) -> ok

> See external documentation.

setQuality(This::wxPrintData(), Quality::integer()) -> ok

> See external documentation.

destroy(This::wxPrintData()) -> ok

> Destroys this object, do not use object again

## Authors

<>