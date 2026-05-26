---
title: "pstopdf(1): convert EPS to PDF - Linux man page"
source: "https://linux.die.net/man/1/pstopdf"
---

# pstopdf(1) - Linux man page

## Name

pstopdf - convert EPS to PDF

## Synopsis

**pstopdf** [ *OPTION* ... ] *FILE* [ ... ]

## Description

**pstopdf** converts EPS (encapsulated PostScript) to PDF.

## Options

**--help**

Print usage and version information.
**--convert**
: Convert EPS to PDF. This option is assumed if none is given.

**--method=** *string*
: What method to use for bounding boxes when converting to PDF. Specify one of **crop** , **bounded** (the default), or **raw** . Older versions of ConTeXt used numerical methods (1, 2, or 3).

**--resolution=** *string*
: The resolution to use when when converting to pdf. Specify one of **low** , **normal** , **medium** , **high** , **printer** , **print** , **screen** , **ebook** , or **default** .

**--request**
: Handle exa request file.

**--watch**
: Watch folders for conversions ( *untested* ).

## Examples

To make *cow.pdf* :

```
pstopdf cow.eps
```

or (one of several equivalents):

```
pstopdf --convert cow.eps cow.pdf
```

## See Also

**[epstopdf](https://linux.die.net/man/1/epstopdf)** (1), **[mptopdf](https://linux.die.net/man/1/mptopdf)** (1), **[ps2pdf](https://linux.die.net/man/1/ps2pdf)** (1), **[texexec](https://linux.die.net/man/1/texexec)** (1).

ConTeXt wiki.

## Author

This (incomplete) manual page was written by Sanjoy Mahajan <[sanjoy@mit.edu](mailto:sanjoy@mit.edu)>. It is in the public domain.

## Referenced By

**[texmfstart](https://linux.die.net/man/1/texmfstart)** (1)