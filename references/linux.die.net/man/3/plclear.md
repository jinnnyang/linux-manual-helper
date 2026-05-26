---
title: "plclear(3): Clear current page - Linux man page"
source: "https://linux.die.net/man/3/plclear"
---

# plclear(3) - Linux man page

## Name

**plclear** - Clear current (sub)page

## Synopsis

**plclear** ()

## Description

Clears the current page, effectively erasing everything that have been drawn. This command only works with interactive drivers; if the driver does not support this, the page is filled with the background color in use. If the current page is divided into subpages, only the current subpage is erased. The nth subpage can be selected with ***pladv** (3plplot)* (n).

Redacted form: General: **plclear()** Perl/PDL: Not available?

This function is not used in any examples.

## Authors

Geoffrey Furnish and Maurice LeBrun wrote and maintain PLplot. This man page was automatically generated from the DocBook source of the PLplot documentation, maintained by Alan W. Irwin and Rafael Laboissiere.

## See Also

PLplot documentation at [http://plplot.sourceforge.net/resources](http://plplot.sourceforge.net/resources).