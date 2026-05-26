---
title: "obconformer(1): make conformer coordinates - Linux man page"
source: "https://linux.die.net/man/1/obconformer"
---

# obconformer(1) - Linux man page

## Name

**obconformer** - generate conformer coordinates

## Synopsis

**obconformer** *# of conformers # of optimization steps filename*

: 
  ## Description

The obconformer tool can be used as part of a conformational study by generating random conformers using a Monte Carlo search. The best conformer out of the batch of conformers will be output, after taking the supplied number of geometry optimization steps. By default, obconformer uses the MMFF94 force field.

## Examples

obconformer 250 100 baseconformer.sdf >rotamer1.sdf

Generate the best conformer (out of 250) of baseconformer.sdf and write it to rotamer1.sdf after 100 geometry optimization steps

## See Also

**[babel](https://linux.die.net/man/1/babel)** (1), **[obenergy](https://linux.die.net/man/1/obenergy)** (1), **[obfit](https://linux.die.net/man/1/obfit)** (1), **[obgrep](https://linux.die.net/man/1/obgrep)** (1), **[obminimize](https://linux.die.net/man/1/obminimize)** (1), **[obrotate](https://linux.die.net/man/1/obrotate)** (1).

The web pages for Open Babel can be found at: < **[http://openbabel.org/](http://openbabel.org/)** >

## Authors

Open Babel is developed by a cast of many, including currrent maintainers Geoff Hutchison, Chris Morley, Michael Banck, and innumerable others who have contributed fixes and additions. For more contributors to Open Babel, see < **[http://openbabel.org/wiki/THANKS](http://openbabel.org/wiki/THANKS)** >

## Copyright

Copyright © 1998-2001 by OpenEye Scientific Software, Inc.  
Some portions Copyright © 2001-2008 by Geoffrey R. Hutchison and other contributors.

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation version 2 of the License.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

Open Babel 2.2 July 4, 2008 Open Babel 2.2

## Referenced By

**[obgen](https://linux.die.net/man/1/obgen)** (1)