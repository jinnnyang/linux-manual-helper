---
title: "ppmdim(1): dim PPM image - Linux man page"
source: "https://linux.die.net/man/1/ppmdim"
---

# ppmdim(1) - Linux man page

## Name

ppmdim - dim a PPM image

## Synopsis

ppmdim *dimfactor* [ *ppmfile* ]

## Description

This program is part of **Netpbm** (1).

This program is largely obsoleted by the more general **[pamfunc](https://linux.die.net/man/1/pamfunc)** (1) **(use** the **-multiplier** option). **ppmdim** remains for backward compatibility and also because its use of integer arithmetic may make it faster.

**ppmdim** reads a PPM image input. Diminishes its brightness by the specified dimfactor. The dimfactor may be in the range from 0.0 (total blackness, deep night, nada, null, nothing) to 1.0 (original picture's brightness).

## See Also

**ppm** (1), **[pamfunc](https://linux.die.net/man/1/pamfunc)** (1),

## Author

Copyright © 1993 by Frank Neumann

## Referenced By

**[pamarith](https://linux.die.net/man/1/pamarith)** (1), **[pnmnorm](https://linux.die.net/man/1/pnmnorm)** (1), **[ppmbrighten](https://linux.die.net/man/1/ppmbrighten)** (1), **[ppmntsc](https://linux.die.net/man/1/ppmntsc)** (1), **[ppmshift](https://linux.die.net/man/1/ppmshift)** (1), **[ppmtv](https://linux.die.net/man/1/ppmtv)** (1)