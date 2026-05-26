---
title: afm2tfm(1) - Linux man page
source: "https://linux.die.net/man/1/afm2tfm"
---

# afm2tfm(1) - Linux man page

## Name

afm2tfm - convert Adobe font metrics to TeX font metrics

## Description

PostScript fonts are (or should be) accompanied by font metric files such as **Times-Roman.afm,** which describes the characteristics of the font called Times-Roman. To use such fonts with TeX, we need TFM files that contain similar information. This program does that conversion. For more information, print out the dvips manual.

## Files

*psfonts.map* in the config directory used by dvips (update this).  
*../afm/Makefile* in the dvips sources (look at this for examples).

## See Also

***[dvips](https://linux.die.net/man/1/dvips)** (1)* , ***[tex](https://linux.die.net/man/1/tex)** (1)* , ***[vptovf](https://linux.die.net/man/1/vptovf)** (1)*

## Bugs

An option to add letterspacing to the virtual font was rejected by Knuth because it would make the fi and fl ligatures break the normal rhythmic pattern.

## Authors

Tomas Rokicki <[rokicki@cs.stanford.edu](mailto:rokicki@cs.stanford.edu)> and Donald E. Knuth

## Referenced By

**[ps2pk](https://linux.die.net/man/1/ps2pk)** (1)