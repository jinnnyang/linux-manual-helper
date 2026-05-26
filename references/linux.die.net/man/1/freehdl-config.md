---
title: "freehdl-config(1): FreeHDL config script - Linux man page"
source: "https://linux.die.net/man/1/freehdl-config"
---

# freehdl-config(1) - Linux man page

## Name

FreeHDL-CONFIG - The FreeHDL configuration script.

## Synopsis

**freehdl-config** [ *OPTION* ] ...

## Description

**FreeHDL** is a parser/compiler/simulator suite for the hardware description language VHDL. VHDL'93 as well as VHDL'87 files are supported.

**FreeHDL-CONFIG** can be used to obtain the installation (path) configuration of the FreeHDL package.

## Options

**-v, --version**
: show installed FreeHDL version

**-h, --help**
: show usage info

**-l, --ldflags**
: print libraries to link with

**-libs, --libtool**
: print libtool libraries to link with

**-ieee, --ieee**
: print IEEE libtool libraries to link with

**-c, --cxxflags**
: print C++ compiler flags to compile with

**-cxx, --cxx**
: print C++ compiler **-linker, --linker** print libtool linker

## See Also

***[gvhdl](https://linux.die.net/man/1/gvhdl)** (1)* , ***[freehdl-v2cc](https://linux.die.net/man/1/freehdl-v2cc)** (1)* , ***[v2cc.libs](https://linux.die.net/man/5/v2cc.libs)** (5)*

## Availability

The latest version of FreeHDL can always be obtained from **www.freehdl.seul.org**

## Reporting Bugs

Known bugs are documented within the BUGS file. If your report addresses a parser related topic then contact Marius Vollmer <[mvo@zagadka.ping.de](mailto:mvo@zagadka.ping.de)>. If it is related to the code generator or compiler then send an email to Edwin Naroska <[edwin@ds.e-technik.uni-dortmund.de](mailto:edwin@ds.e-technik.uni-dortmund.de)>. If your are not sure send it to Edwin. He will take care of forwarding your report to the appropriate recipient.

## Copyright

Stefan Jahn © 2006 <[stefan@lkcc.org](mailto:stefan@lkcc.org)>

This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## Authors

Written by Stefan Jahn <[stefan@lkcc.org](mailto:stefan@lkcc.org)>.

## Referenced By

**[freehdl-gennodes](https://linux.die.net/man/1/freehdl-gennodes)** (1)