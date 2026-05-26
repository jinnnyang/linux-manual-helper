---
title: wxprintpreview(3) - Linux man page
source: "https://linux.die.net/man/3/wxprintpreview"
---

# wxprintpreview(3) - Linux man page

## Name

wxPrintPreview - See external documentation: wxPrintPreview.

## Description

See external documentation: wxPrintPreview.

## Data Types

> *wxPrintPreview()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new(Printout::wxPrintout() (see module wxPrintout)) -> wxPrintPreview()

> Equivalent to **new(Printout, [])** .

new(Printout::wxPrintout() (see module wxPrintout), Options::[Option]) -> wxPrintPreview()

> Types:
> : 
>   Option = {printoutForPrinting, wxPrintout() (see module wxPrintout)} | {data, wxPrintDialogData() (see module wxPrintDialogData)}

> See external documentation.

new(Printout::wxPrintout() (see module wxPrintout), PrintoutForPrinting::wxPrintout() (see module wxPrintout), Data::wxPrintData() (see module wxPrintData)) -> wxPrintPreview()

> See external documentation.

getCanvas(This::wxPrintPreview()) -> wxPreviewCanvas() (see module wxPreviewCanvas)

> See external documentation.

getCurrentPage(This::wxPrintPreview()) -> integer()

> See external documentation.

getFrame(This::wxPrintPreview()) -> wxFrame() (see module wxFrame)

> See external documentation.

getMaxPage(This::wxPrintPreview()) -> integer()

> See external documentation.

getMinPage(This::wxPrintPreview()) -> integer()

> See external documentation.

getPrintout(This::wxPrintPreview()) -> wxPrintout() (see module wxPrintout)

> See external documentation.

getPrintoutForPrinting(This::wxPrintPreview()) -> wxPrintout() (see module wxPrintout)

> See external documentation.

isOk(This::wxPrintPreview()) -> bool()

> See external documentation.

paintPage(This::wxPrintPreview(), Canvas::wxPreviewCanvas() (see module wxPreviewCanvas), Dc::wxDC() (see module wxDC)) -> bool()

> See external documentation.

print(This::wxPrintPreview(), Interactive::bool()) -> bool()

> See external documentation.

renderPage(This::wxPrintPreview(), PageNum::integer()) -> bool()

> See external documentation.

setCanvas(This::wxPrintPreview(), Canvas::wxPreviewCanvas() (see module wxPreviewCanvas)) -> ok

> See external documentation.

setCurrentPage(This::wxPrintPreview(), PageNum::integer()) -> bool()

> See external documentation.

setFrame(This::wxPrintPreview(), Frame::wxFrame() (see module wxFrame)) -> ok

> See external documentation.

setPrintout(This::wxPrintPreview(), Printout::wxPrintout() (see module wxPrintout)) -> ok

> See external documentation.

setZoom(This::wxPrintPreview(), Percent::integer()) -> ok

> See external documentation.

destroy(This::wxPrintPreview()) -> ok

> Destroys this object, do not use object again

## Authors

<>