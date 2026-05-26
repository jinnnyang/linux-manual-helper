---
title: kpsewhere(1) - Linux man page
source: "https://linux.die.net/man/1/kpsewhere"
---

# kpsewhere(1) - Linux man page

## Name

kpsewhere - Expanding **kpsewhich** to separately iterate over each texmf tree listed in $TEXMF.

## Synopsis

**kpsewhere** [ *kpsewhich-OPTIONS* ... ] *COMMAND*

## Description

**kpsewhere** is an extension to **kpsewhich** (as **where** is for **which** in tcsh). The intention is to provide a way to check for conflicts/shadowed files. It will, however, only find **one** file per TEXMF tree.

## Options

**-h|--help**
: show a short help message

*****
: all other options are directly handed to kpsewhich

## See Also

***[kpsewhich](https://linux.die.net/man/1/kpsewhich)** (1)*

*Kpathsea: A library for path searching* (info or DVI file)

Web page: <[http://tug.org/texlive/](http://tug.org/texlive/)>

## Bugs

None known, but report any bugs found to <[tex-live@tug.org](mailto:tex-live@tug.org)> (mailing list).

## Author

**kpsewhere** was written by Hans Fredrik Nordhaug <[hans.fredrik@nordhaug.no](mailto:hans.fredrik@nordhaug.no)>, additions by Thomas Esser <[te@dbs.uni-hannover.de](mailto:te@dbs.uni-hannover.de)>, in 2003 and 2004. **kpsewhere** is in the public domain.

This manual page was written by Frank K�ster <[frank@kuesterei.ch](mailto:frank@kuesterei.ch)>, for the Debian GNU/Linux system. It is also in the public domain and may be used and changed by others without contacting the author. Any mistakes or omissions in the manual page are my fault; inquiries about or corrections to this manual page should be directed to me (and not to the primary author).