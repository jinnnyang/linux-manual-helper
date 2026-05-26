---
title: "admsxml(1): automatic device model synthesizer - Linux man page"
source: "https://linux.die.net/man/1/admsxml"
---

# admsxml(1) - Linux man page

## Name

admsXml - An automatic device model synthesizer.

## Synopsis

**admsXml** source [ *OPTIONS* ] **-e** script1 [-e script2 ...]

## Description

admsXml is a code generator that converts electrical compact device models specified in high-level description language into ready-to-compile c code for the API of spice simulators.

## Files

source
: verilog-ams source code

script1, ...
: admst scripts (xml format)

## Options

**-D** NAME
: predefine NAME as a macro, with definition '1'

**-D** NAME=DEFINITION
: predefine NAME as a macro, with definition DEFINITION

**-I** DIR
: Add directory DIR to search path for header files

**-x**
: ignore file .adms.implicit.xml

**-xv**
: do not check version number of scripts

**-i** , **--info**
: miscellaneous info (release, web site, mailing list)

**-v** , **--version**
: version number

**-h** , **--help**
: short help

## Environment Variables

- adms_info="yes"|"no"
: print info [default=yes]

- adms_usage="yes"|"no"
: print usage [default=yes]

- adms_verbose="yes"|"no"
: print messages [default=no]

- adms_debug="yes"|"no"
: print more messages [default=no]

- adms_dbg_vla="yes"|"no"
: debug messages during vla parsing [default=no]

- adms_dbg_xml="yes"|"no"
: debug messages during xml parsing [default=no]

- adms_dbg_pre="yes"|"no"
: debug messages during vla preprocessing [default=no]

## Availability

The latest version of admsXml can always be obtained from **mot-adms.sourceforge.net**

## Reporting Bugs

Known bugs are documented within the BUGS file. Report bugs to <[r29173@users.sourceforge.net](mailto:r29173@users.sourceforge.net)>.

## Copyright

This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## Authors

Written by Laurent Lemaitre <[r29173@users.sourceforge.net](mailto:r29173@users.sourceforge.net)>.