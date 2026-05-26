---
title: genreflex-rootcint(1) - Linux man page
source: "https://linux.die.net/man/1/genreflex-rootcint"
---

# genreflex-rootcint(1) - Linux man page

## Name

genreflex-rootcint - ROOT Dictionary generator using REFLEX/GCCXML

## Synopsis

```
rootcint header_file[+][-][!] ... [LinkDef.h] > dict_file
rootcint [-f] dict_file [-c] header_file[+][-][!] ... [LinkDef.h]
```

## Description

**genreflex-rootcint** is called by ***[rootcint](https://linux.die.net/man/1/rootcint)** (1)* if the option **-gccxml** is specified, and ***[gccxml](https://linux.die.net/man/1/gccxml)** (1)* is found.

## See Also

***[rootcint](https://linux.die.net/man/1/rootcint)** (1)* , ***[gccxml](https://linux.die.net/man/1/gccxml)** (1)* , ***[root](https://linux.die.net/man/1/root)** (1)* , ***cint** (1)*

**rootcint** is documented fully on the ROOT web site.

## Original Authors

The ROOT team (see web page above):

> **Rene Brun** and **Fons Rademakers**

## Copyright

This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.

This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.

You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301 USA

## Author

This manual page was written by Christian Holm Christensen <[cholm@nbi.dk](mailto:cholm@nbi.dk)>, for the Debian GNU/Linux system (but may be used by others).