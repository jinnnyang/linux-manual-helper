---
title: dzen2-gdbar(1) - Linux man page
source: "https://linux.die.net/man/1/dzen2-gdbar"
---

# dzen2-gdbar(1) - Linux man page

## Name

dzen2-gdbar - generates fully graphical progress meters

## Synopsis

**dzen2-gdbar** [-w *characters* ] [-s *symbol* ] [-fg *color* ] [-bg *color* ] [-min *minvalue* ] [-max *maxvalue* ] [-l *string* ] [-nonl] [-o]

## Description

**gdbar** application that generates fully graphical progress meters, from some values you supply to it.

It has the same input semantics as dbar (see ***dbar (1)*** ). In contrast to dbar, gdbar draws fully graphical meters which are only useful in combination with dzen.

See the usage examples for a description of the expected input format.

## Options

A summary of options is included below.

**-max**
: Value to be considered 100% (default: 100)

**-min**
: Value to be considered 0% (default: 0)

**-fg**
: Foreground color. (default white)

**-bg**
: Bacground color (default darkgrey)

**-w**
: Size in pixels to be considered 100% in the bar (default: 80 )

**-h**
: Bar height.

**-l**
: label to be prepended to the bar (default: '' )

**-o**
: Draw conky style meters.

**-nonl**
: no new line, don't put '0 at the end of the bar (default: do print '0)

Dbar was written by Robert Manea.

This manual page was written by bertagaz <[bertagaz@ptitcanardnoir.org](mailto:bertagaz@ptitcanardnoir.org)>, for the Debian project (but may be used by others).