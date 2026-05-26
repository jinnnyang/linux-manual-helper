---
title: obrotamer(1) - Linux man page
source: "https://linux.die.net/man/1/obrotamer"
---

# obrotamer(1) - Linux man page

## Name

**obrotamer** - generate conformer/rotamer coordinates

## Synopsis

**obrotamer** *filename*

: 
  ## Description

The obrotamer tool can be used as part of a conformational search by generating random isomers based on rotating dihedral angles. These rotamers are not conformers -- that is, obrotamer does not perform geometry optimization after generating the rotamer structure. The obminimize tool can do geometry optimization using molecular mechanics.

## Examples

obrotamer baseconformer.sdf >rotamer1.sdf

Generate a random rotational isomer of baseconformer.sdf and write it to rotamer1.sdf

## See Also

**[babel](https://linux.die.net/man/1/babel)** (1), **[obenergy](https://linux.die.net/man/1/obenergy)** (1), **[obfit](https://linux.die.net/man/1/obfit)** (1), **[obgrep](https://linux.die.net/man/1/obgrep)** (1), **[obminimize](https://linux.die.net/man/1/obminimize)** (1), **[obrotate](https://linux.die.net/man/1/obrotate)** (1).

The web pages for Open Babel can be found at: < **[http://openbabel.org/](http://openbabel.org/)** >

## Authors

Open Babel is developed by a cast of many, including currrent maintainers Geoff Hutchison, Chris Morley, Michael Banck, and innumerable others who have contributed fixes and additions. For more contributors to Open Babel, see < **[http://openbabel.org/wiki/THANKS](http://openbabel.org/wiki/THANKS)** >

## Copyright

Copyright © 1998-2001 by OpenEye Scientific Software, Inc.  
Some portions Copyright © 2001-2007 by Geoffrey R. Hutchison and other contributors.

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation version 2 of the License.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

Open Babel 2.2 July 4, 2008 Open Babel 2.2