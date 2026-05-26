---
title: blib(3) - Linux man page
source: "https://linux.die.net/man/3/blib"
---

# blib(3) - Linux man page

## Name

blib - Use MakeMaker's uninstalled version of a package

## Synopsis

```
perl -Mblib script [args...]

perl -Mblib=dir script [args...]
```

## Description

Looks for MakeMaker-like *'blib'* directory structure starting in *dir* (or current directory) and working back up to five levels of '..'.

Intended for use on command line with **-M** option as a way of testing arbitrary scripts against an uninstalled version of a package.

However it is possible to :

```
use blib;
or
use blib '..';
```

etc. if you really must.

## Bugs

Pollutes global name space for development only task.

## Author

Nick Ing-Simmons [nik@tiuk.ti.com](mailto:nik@tiuk.ti.com)