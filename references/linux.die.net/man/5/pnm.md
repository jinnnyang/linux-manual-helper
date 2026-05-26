---
title: "pnm(5): Netpbm superformat - Linux man page"
source: "https://linux.die.net/man/5/pnm"
---

# pnm(5) - Linux man page

## Name

pnm - Netpbm superformat

## Description

The PNM format is just an abstraction of the PBM, PGM, and PPM formats. I.e. the name 'PNM' refers collectively to PBM, PGM, and PPM.

The name 'PNM' is an acronym derived from 'Portable Any Map.' This derivation makes more sense if you consider it in the context of the other Netpbm format names: PBM, PGM, and PPM.

The more general term 'Netpbm format' refers to the PNM formats plus PAM.

PNM is principally used with **Netpbm** (1).

Note that besides being names of formats, PBM, PGM, PPM, and PNM are also classes of programs. A PNM program can take PBM, PGM, or PPM input. That's nothing special -- a PPM program can too. But a PNM program can often produce multiple output formats as well, and a PNM program can see the difference between PBM, PGM, and PPM input and respond to each differently whereas a PPM program sees everything as if it were PPM. This is discussed more in **the** description of the netpbm programs (1).

'pnm' also appears in the names of the most general **Netpbm** library **routines** (1), **some** of **which** aren't **even** related to the PNM format.

## See Also

**ppm** (1), **pgm** (1), **pbm** (1), **pam** (1), **programs** that **process** PNM **(1), libnetpbm** (1)

## Referenced By

**[c44](https://linux.die.net/man/1/c44)** (1), **[ddjvu](https://linux.die.net/man/1/ddjvu)** (1), **[mencoder](https://linux.die.net/man/1/mencoder)** (1), **[pic](https://linux.die.net/man/1/pic)** (1), **[pnm2ppa](https://linux.die.net/man/1/pnm2ppa)** (1), **[pnmtoy4m](https://linux.die.net/man/1/pnmtoy4m)** (1), **[potrace](https://linux.die.net/man/1/potrace)** (1), **[tuxpaint-import](https://linux.die.net/man/1/tuxpaint-import)** (1), **[y4mtopnm](https://linux.die.net/man/1/y4mtopnm)** (1), **[y4mtoppm](https://linux.die.net/man/1/y4mtoppm)** (1)