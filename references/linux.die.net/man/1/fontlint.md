---
title: "fontlint(1): check font - Linux man page"
source: "https://linux.die.net/man/1/fontlint"
---

# fontlint(1) - Linux man page

## Name

**fontlint - check a font**

## Synopsis

**fontlint** *fontfile ...*

## Description

The program **fontlint** loads a font (or more than one), which may be in any format **[fontforge](https://linux.die.net/man/1/fontforge)** (1) can read, and checks the font for certain common errors

: * Intersecting contours
: * Incorrectly oriented contours
: * Extrema not marked by points

And for PostScript fonts:
: * Too many points in a glyph
: * Too many hints in a glyph
: * Bad glyph name

## Options

None.

## See Also

**[fontforge](https://linux.die.net/man/1/fontforge)** (1)

The HTML version of the *fontforge* manual at:  
[http://fontforge.sourceforge.net/](http://fontforge.sourceforge.net/)

## Author

Copyright © 2007 by George Williams ([gww@silcom.com](mailto:gww@silcom.com)).