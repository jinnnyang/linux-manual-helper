---
title: rlibmap(1) - Linux man page
source: "https://linux.die.net/man/1/rlibmap"
---

# rlibmap(1) - Linux man page

## Name

rlibmap - ROOT utility to create class to library maps

## Synopsis

**rlibmap** [-f] [[-r|-o] *mapfile* ] -l *library* -d *dependecy* -c *Linkdef*

## Description

Creates a map from classes to shared libraries that contain these classes.

## Options

**--help**
: Gives a short list of options avaliable, and exit

**-f**
: What!?

**-r** *mapfile*
: Read map file *mapfile*

**-o** *mapfile*
: Output on *mapfile*

**-l** *sofile*
: Library to inspect

**-d** *depsofile*
: Dependency library.

**-c** *linkdef*
: Specify **CINT** linkdef to use

## See Also

***[root](https://linux.die.net/man/1/root)** (1)* , ***[rootcint](https://linux.die.net/man/1/rootcint)** (1)*

See also the **ROOT** webpages: [http://root.cern.ch](http://root.cern.ch/)

## Original Authors

The ROOT team (see web page above):

> **Rene Brun** and **Fons Rademakers**

## Copyright

This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.

This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.

You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301 USA

## Author

This manual page was written by Christian Holm Christensen <[cholm@nbi.dk](mailto:cholm@nbi.dk)>, for the Debian GNU/Linux system (but may be used by others).

## Referenced By

**[genmap](https://linux.die.net/man/1/genmap)** (1)