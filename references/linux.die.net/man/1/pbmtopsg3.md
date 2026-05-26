---
title: pbmtopsg3(1) - Linux man page
source: "https://linux.die.net/man/1/pbmtopsg3"
---

# pbmtopsg3(1) - Linux man page

## Name

pbmtopsg3 - convert PBM images to Postscript with G3 fax compression

## Synopsis

**pbmtopsg3** [ **--title=** *title* ] [ **--dpi=** *dpi* ] [ *filespec* ]

## Description

This program is part of **Netpbm** (1).

**pbmtopsg3** converts the PBM images in the input PBM file to pages in a Postscript file encoded with G3 fax compression.

If you don't specify *filespec* , the input is from Standard Input.

Remember that you can create a multi-image PBM file simply by concatenating single-image PBM files, so if each page is in a different file, you might do:

```
cat faxpage* | pbmtopsg3 >fax.ps
```

## Options

**-title**

The Postscript title value. Default is no title.

**-dpi**

The resolution of the Postscript output. Default is 72 dpi.

## See Also

**[pnmtops](https://linux.die.net/man/1/pnmtops)** (1), **[pstopnm](https://linux.die.net/man/1/pstopnm)** (1), **[gs](https://linux.die.net/man/1/gs)** (1), **[pstopnm](https://linux.die.net/man/1/pstopnm)** (1), **[pbmtolps](https://linux.die.net/man/1/pbmtolps)** (1), **[pbmtoepsi](https://linux.die.net/man/1/pbmtoepsi)** (1), **[pbmtog3](https://linux.die.net/man/1/pbmtog3)** (1), **[g3topbm](https://linux.die.net/man/1/g3topbm)** (1), **pbm** (1)