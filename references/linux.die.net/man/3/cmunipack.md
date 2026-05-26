---
title: cmunipack(3) - Linux man page
source: "https://linux.die.net/man/3/cmunipack"
---

# cmunipack(3) - Linux man page

## Name

cmunipack - CCD astrophotometry software package

## Description

The software package C-Munipack presents the complete system for reduction of images carried out by CCD camera, oriented at the observation of variable stars. The specific programs of reduction process can be called from command line or via intuitive graphical user interface. For developers a dynamic-link library with powerfull interface is available.

The project is based on the previous Munipack package, the programs have the same name, but contrary to Munipack, it is coded in C language and it contains a several new functions and tools in addition. Assignment of the command-line parameters and the configuration files is similar in both projects, exceptions are described in the project documentation.

## Authors

The project manager David Motl is also the author of the most part of the source codes. Some algorithms originates from Munipack package, coded by Filip Hroch. Algorithms for aperture photometry originates from Daophot software by P. B. Stetson. Munifind algorithm originates from Varfind tool written by Rudolf Novak and Lukas Kral.

The package uses the FITSIO library (Dr. William Pence, NASA), and the James Clark's EXPAT library.

The english version of the documentation was written by David Motl with great help of Petr Lutcha and Jitka Kudrnacova.

## Home Page

[http://c-munipack.sourceforge.net/](http://c-munipack.sourceforge.net/)

## Bug Reports

David Motl, [dmotl@volny.cz](mailto:dmotl@volny.cz)

## Copying

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

## See Also

***[muniwin](https://linux.die.net/man/1/muniwin)** (1)* , ***[meanbias](https://linux.die.net/man/1/meanbias)** (1)* , ***[meandark](https://linux.die.net/man/1/meandark)** (1)* , ***[autoflat](https://linux.die.net/man/1/autoflat)** (1)* , ***[biasbat](https://linux.die.net/man/1/biasbat)** (1)* , ***[darkbat](https://linux.die.net/man/1/darkbat)** (1)* , ***[flatbat](https://linux.die.net/man/1/flatbat)** (1)* , ***[timebat](https://linux.die.net/man/1/timebat)** (1)* , ***[airmass](https://linux.die.net/man/1/airmass)** (1)* , ***[helcor](https://linux.die.net/man/1/helcor)** (1)* , ***[kombine](https://linux.die.net/man/1/kombine)** (1)* , ***[konve](https://linux.die.net/man/1/konve)** (1)* , ***[muniphot](https://linux.die.net/man/1/muniphot)** (1)* , ***[munimatch](https://linux.die.net/man/1/munimatch)** (1)* , ***[munilist](https://linux.die.net/man/1/munilist)** (1)*