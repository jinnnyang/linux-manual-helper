---
title: "dvitype(1): translate dvi file for humans - Linux man page"
source: "https://linux.die.net/man/1/dvitype"
---

# dvitype(1) - Linux man page

## Name

dvitype - translate a dvi file for humans

## Synopsis

**dvitype** *dvi_name[.dvi]*

## Description

This manual page is not meant to be exhaustive. The complete documentation for this version of TeX can be found in the info file or manual *Web2C: A TeX implementation* .

The **dvitype** program translates a DVI (DeVice Independent) file output by (for example) **[tex](https://linux.die.net/man/1/tex)** (1) or **[gftodvi](https://linux.die.net/man/1/gftodvi)** (1), to a file that humans can read. It also serves as a DVI file-validating program (i.e., if **dvitype** can read it, it's correct) and as an example of a DVI-reading program for future device drivers.

The output file can include all commands, just the important ones, or none at all (in which case only errors are reported). A subinterval of pages may be selected for transliteration; the magnification and resolution of the ''output device'' may be changed; and so on. All options are specified with an on-line dialog.

The *.dvi* extension is supplied if omitted from *dvi_name* . The output goes to *stdout* .

## Environment

The environment variable TEXFONTS is used to search for the TFM files used in the DVI file. See **[tex](https://linux.die.net/man/1/tex)** (1) for the details of the searching. If TEXFONTS is not set, it uses the system default.

## See Also

**[gftype](https://linux.die.net/man/1/gftype)** (1), **[pktype](https://linux.die.net/man/1/pktype)** (1).  
Donald E. Knuth, *TeX* for *nroffware* .

## Bugs

The interactive dialog should be replaced by command-line options, as with **gftype** .

## Authors

Donald E. Knuth wrote the program. It was published as part of the *TeX for nroffware* technical report, available from the TeX Users Group. Howard Trickey and Pavel Curtis originally ported it to Unix.

## Referenced By

**[dt2dv](https://linux.die.net/man/1/dt2dv)** (1), **[dv2dt](https://linux.die.net/man/1/dv2dt)** (1), **[dvipos](https://linux.die.net/man/1/dvipos)** (1)