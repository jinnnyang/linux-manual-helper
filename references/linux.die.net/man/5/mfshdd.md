---
title: mfshdd.cfg(5) - Linux man page
source: "https://linux.die.net/man/5/mfshdd.cfg"
---

# mfshdd.cfg(5) - Linux man page

## Name

mfshdd.cfg - list of MooseFS storage directories for **mfschunkserver**

## Description

The file **mfshdd.cfg** contains list of directories (mountpoints) used for MooseFS storage (one per line). Directory prefixed by ***** character causes given directory to be freed by replicating all data already stored there to another locations. Lines starting with **#** character are ignored as comments (since MooseFS 1.6.0).

## Copyright

Copyright 2008-2009 Gemius SA.

MooseFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.

MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with MooseFS. If not, see <[http://www.gnu.org/licenses/](http://www.gnu.org/licenses/)>.

## See Also

***[mfschunkserver](https://linux.die.net/man/8/mfschunkserver)** (8)* , ***[mfschunkserver.cfg](https://linux.die.net/man/5/mfschunkserver.cfg)** (5)*