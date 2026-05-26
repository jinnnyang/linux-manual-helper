---
title: wxfontdata(3) - Linux man page
source: "https://linux.die.net/man/3/wxfontdata"
---

# wxfontdata(3) - Linux man page

## Name

wxFontData - See external documentation: wxFontData.

## Description

See external documentation: wxFontData.

## Data Types

> *wxFontData()* :
> 
> An object reference, The representation is internal and can be changed without notice. It can't be used for comparsion stored on disc or distributed for use on other nodes.

## Exports

new() -> wxFontData()

> See external documentation.

new(Data::wxFontData()) -> wxFontData()

> See external documentation.

enableEffects(This::wxFontData(), Flag::bool()) -> ok

> See external documentation.

getAllowSymbols(This::wxFontData()) -> bool()

> See external documentation.

getColour(This::wxFontData()) -> colour() (see module wx)

> See external documentation.

getChosenFont(This::wxFontData()) -> wxFont() (see module wxFont)

> See external documentation.

getEnableEffects(This::wxFontData()) -> bool()

> See external documentation.

getInitialFont(This::wxFontData()) -> wxFont() (see module wxFont)

> See external documentation.

getShowHelp(This::wxFontData()) -> bool()

> See external documentation.

setAllowSymbols(This::wxFontData(), Flag::bool()) -> ok

> See external documentation.

setChosenFont(This::wxFontData(), Font::wxFont() (see module wxFont)) -> ok

> See external documentation.

setColour(This::wxFontData(), Colour::colour() (see module wx)) -> ok

> See external documentation.

setInitialFont(This::wxFontData(), Font::wxFont() (see module wxFont)) -> ok

> See external documentation.

setRange(This::wxFontData(), MinRange::integer(), MaxRange::integer()) -> ok

> See external documentation.

setShowHelp(This::wxFontData(), Flag::bool()) -> ok

> See external documentation.

destroy(This::wxFontData()) -> ok

> Destroys this object, do not use object again

## Authors

<>