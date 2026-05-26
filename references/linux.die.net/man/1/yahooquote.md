---
title: "yahooquote(1): stock quotes from Yahoo! - Linux man page"
source: "https://linux.die.net/man/1/yahooquote"
---

# yahooquote(1) - Linux man page

## Name

yahooquote - Get stock quotes from Yahoo!

## Synopsis

```
yahooquote SAPG.F JARD.SI 0307.HK BII.L DIA INTC T BCE.TO \
         CDL.NZ CTI.AX SCIL.SI TELMEXL.MX FTE.PA OLIV.MI  \
         TEF.MC VOLVA.ST EBTP4.SA
yahooquote --verbose T BCE.TO DTEGN.F
```

## Description

This scripts provides a simple example for the use of **Finance::YahooQuote** as well as a simple check means of downloading a quote, or checking a symbol.

## Copyright

Copyright 1998 - 2002 Dj Padzensky Copyright 2002 Dirk Eddelbuettel

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

The information that you obtain with this library may be copyrighted by Yahoo! Inc., and is governed by their usage license. See [http://www.yahoo.com/docs/info/gen_disclaimer.html](http://www.yahoo.com/docs/info/gen_disclaimer.html) for more information.

## Author

Dj Padzensky ("[djpadz@padz.net](mailto:djpadz@padz.net)"), PadzNet, Inc., wrote the original version which Dirk Eddelbuettel ("[edd@debian.org](mailto:edd@debian.org)") extended slightly.

## See Also

Finance::YahooQuote