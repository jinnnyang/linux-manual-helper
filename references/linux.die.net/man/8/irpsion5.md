---
title: "irpsion5(8): IrDA connectivity to Psion V PDA - Linux man page"
source: "https://linux.die.net/man/8/irpsion5"
---

# irpsion5(8) - Linux man page

## Name

irpsion5 - IrDA connectivity to a Psion V PDA

## Synopsis

**irpsion5** [ ***-s file*** ] [ ***-r*** ] [ ***-b*** ] [ ***-v*** ] [ ***-q*** ] [ ***-S ms*** ] [ ***-D n*** ]

## Options

**-s file** send file to the Psion

**-r** receive a file from the Psion

**-b** receive multiple files (batch mode)

**-v** verbose mode, progress indication

**-q** quiet mode, no progress indication

**-S ms** set discovery slot timeout, standard 80ms, default 120ms

**-D n** debug level

## Description

N.N.

**irpsion5** must be run as root or installed setuid root, as it requires root privileges.

## Examples

N.N.

## Diagnostics

Error: unknown switch %s

Call without args for usage: %s

## See Also

***[irattach](https://linux.die.net/man/8/irattach)** (8)* , ***[irdaping](https://linux.die.net/man/8/irdaping)** (8)* , ***[irdadump](https://linux.die.net/man/8/irdadump)** (8)* , ***[findchip](https://linux.die.net/man/8/findchip)** (8)* , ***irpsion5** (8)* , ***[modprobe](https://linux.die.net/man/8/modprobe)** (8)*

Linux/IrDA Project [http://irda.sourceforge.net](http://irda.sourceforge.net/) -*- Linux/IrDA-Tutorial [http://www.hpl.hp.com/personal/Jean_Tourrilhes/IrDA/index.html](http://www.hpl.hp.com/personal/Jean_Tourrilhes/IrDA/index.html) -*- Infrared-HOWTO [http://tuxmobil.org/howtos.html](http://tuxmobil.org/howtos.html)

## Author

This manual page is written by Werner Heuser <[wehe@tuxmobil.org](mailto:wehe@tuxmobil.org)>. It is based on the READMEs from **irda-utils** by the Linux/IrDA Project and the Linux/IrDA-Tutorial.

## Copyright

Copyright © 2001 Werner Heuser

Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License (GFDL), Version 1.1 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts and no Back-Cover Texts.