---
title: "processcsv.py(1): process virt-top CSV files - Linux man page"
source: "https://linux.die.net/man/1/processcsv.py"
---

# processcsv.py(1) - Linux man page

## Name

processcsv.py - process virt-top CSV files

## Summary

```
virt-top --csv data.csv
processcsv.py < data.csv
```

## Description

virt-top is a **[top](https://linux.die.net/man/1/top)** (1)-like utility for showing stats of virtualized domains.

processcsv.py is a simple Python script that post-processes the output of "virt-top --csv".

It is used like this:

```
virt-top --csv data.csv
processcsv.py < data.csv
```

The second command will **overwrite** the following files in the current directory:

"global.csv"
: This contains the global (host) statistics columns from the CSV file.

"domain*NN* .csv" (multiple files)
: For each libvirt domain ID *NN* , a file is created containing the per-domain statistics from the CSV file.

## See Also

**[virt-top](https://linux.die.net/man/1/virt-top)** (1)

## Authors

Richard W.M. Jones <rjones @ redhat . com>

## Copyright

(C) Copyright 2007-2012 Red Hat Inc., Richard W.M. Jones [http://libvirt.org/](http://libvirt.org/)

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY ; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE . See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA .