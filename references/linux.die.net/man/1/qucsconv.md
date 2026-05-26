---
title: "qucsconv(1): tool for data conversion - Linux man pagetemu"
source: "https://linux.die.net/man/1/qucsconv"
---

# qucsconv(1) - Linux man page

## Name

QucsConverter - Command line tool for data conversion.

## Synopsis

**qucsconv** [ *OPTION* ]...

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHLmTYO_0ANpcsTBB8ObBd8&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRPKDFzxU5LqTB_mfUn8_j6wlkoJaR4hNK7_W09u-PDCx5MSjihE6XUevnbHNCyUXnC7QGuvcNDIl4lyXd1htZXaKf50w)

The **QucsConverter** is a command line tool for converting netlists, data files and schematics from other software into data formats used by **Qucs** and its simulation backend.

The software aims to support a variety of data formats and currently supports Qucs datasets, SPICE netlists, CITIfiles, Touchstone, ZVR, VCD and IC-CAP model files as input data format and CSV files, Qucs netlists, libraries and datasets as output data format.

## Options

**-h** , **--help**
: display this help and exit

**-v** , **--version**
: display version information and exit

**-i** FILENAME
: use file as input file (default stdin)

**-o** FILENAME
: use file as output file (default stdout)

**-if** FORMAT
: input data specification (e.g. **touchstone** , **citi** , **qucsdata** , **spice** , **zvr** , **vcd** , **csv** or **mdl** )

**-of** FORMAT
: output data specification (e.g. **touchstone** , **csv** , **qucs** , **qucsdata** or **qucslib** )

**-a** , **--noaction**
: do not include netlist actions in the output

**-g** GNDNODE
: replace ground node

**-d** DATANAME
: data variable specification

**-c** , **--correct**
: enable node correction

## Availability

The latest version of Qucs can always be obtained from **www.sourceforge.net** or **www.freshmeat.net**

## Reporting Bugs

Known bugs are documented within the BUGS file. Report bugs to <[qucs-bugs@lists.sourceforge.net](mailto:qucs-bugs@lists.sourceforge.net)>.

## Copyright

Copyright © 2004, 2005, 2006, 2007 Stefan Jahn <[stefan@lkcc.org](mailto:stefan@lkcc.org)>

This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## Authors

Written by Michael Margraf <[michael.margraf@alumni.tu-berlin.de](mailto:michael.margraf@alumni.tu-berlin.de)>, Raimund Jacob <[raimi@lkcc.org](mailto:raimi@lkcc.org)> and Stefan Jahn <[stefan@lkcc.org](mailto:stefan@lkcc.org)>.