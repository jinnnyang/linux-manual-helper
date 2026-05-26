---
title: "makedbz(8): rebuild dbz files - Linux man page"
source: "https://linux.die.net/man/8/makedbz"
---

# makedbz(8) - Linux man page

## Name

makedbz - rebuild dbz files

## Synopsis

**makedbz** [ **-f** *filename* ] [ **-i** ] [ **-o** ] [ **-s** *size* ]

## Description

*Makedbz* rebuilds ***[dbz](https://linux.die.net/man/3/dbz)** (3)* database. The default name of the text file is *<pathdb in inn.conf>/history* ; to specify a different name, use the '' **-f** '' flag.

## Options

**-f file**
: If the '' **-f** '' flag is used, then the database files are named *file.dir* , *file.index* , and *file.hash* . If the '' **-f** '' flag is not used, then a temporary link to the name *history.n* is made and the database files are written as *history.n.index* , *history.n.hash* and *history.n.dir* .

**-i**
: To ignore the old database use the '' **-i** '' flag. Using the '' **-o** '' or '' **-s** '' flags implies the '' **-i** '' flag.

**-o**
: If the '' **-o** '' flag is used, then the link is not made and any existing history files are overwritten. If the old database exists, *makedbz* will use it to determine the size of the new database.

**-s size**
: The program will also ignore any old database if the '' **-s** '' flag is used to specify the approximate number of entries in the new database. Accurately specifying the size is an optimization that will create a more efficient database. Size is measured in key-value pairs (i.e., lines). (The size should be the estimated eventual size of the file, typically the size of the old file.) For more information, see the discussion of *dbzfresh* and *dbzsize* in ***[dbz](https://linux.die.net/man/3/dbz)** (3)* .

## History

Written by Katsuhiro Kondou <[kondou@nec.co.jp](mailto:kondou@nec.co.jp)> for InterNetNews. This is revision 5909, dated 2002-12-03.

## See Also

***[dbz](https://linux.die.net/man/3/dbz)** (3)* , ***[history](https://linux.die.net/man/5/history)** (5)* , ***[inn.conf](https://linux.die.net/man/5/inn.conf)** (5)* .

## Referenced By

**[makehistory](https://linux.die.net/man/8/makehistory)** (8)