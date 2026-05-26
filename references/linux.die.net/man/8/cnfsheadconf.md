---
title: "cnfsheadconf(8): set CNFS header - Linux man page"
source: "https://linux.die.net/man/8/cnfsheadconf"
---

# cnfsheadconf(8) - Linux man page

## Name

cnfsheadconf - set CNFS header

## Synopsis

**cnfsheadconf** [ **-c CLASS** ] [ **-h** ] [ **-w** ]

## Description

*Cnfsheadconf* reads *<pathetc* in inn.conf>/cycbuff.conf and *<pathetc* in inn.conf>/storage.conf to determine which cycbuffs are available, reads the specified cycbuff, and modifies the header as directed by the interactive user.

## Options

**-c CLASS**
: *Cnfsheadconf* prints status of (and modifies, if appropriate) the specified class.

**-h**
: *Cnfsheadconf* prints usage information.

**-w**
: *Cnfsheadconf* prompts for modifications to make to cycbuff header.

## History

Written by Katsuhiro Kondou <[kondou@nec.co.jp](mailto:kondou@nec.co.jp)> for InterNetNews. This is revision 5909, dated 2002-12-03.

## See Also

***[cycbuff.conf](https://linux.die.net/man/5/cycbuff.conf)** (5)* , ***[inn.conf](https://linux.die.net/man/5/inn.conf)** (5)* , ***[storage.conf](https://linux.die.net/man/5/storage.conf)** (5)* .