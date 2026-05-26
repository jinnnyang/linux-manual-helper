---
title: pod2xhtml(1) - Linux man page
source: "https://linux.die.net/man/1/pod2xhtml"
---

# pod2xhtml(1) - Linux man page

## Name

pod2xhtml - convert .pod files to .xhtml files

## Synopsis

```
pod2xhtml [--help] [--infile INFILE] [--outfile OUTFILE] [OPTIONS]
```

## Description

Converts files from pod format (see perlpod) to XHTML format.

## Options

pod2xhtml takes the following arguments:

• --help - display help

• --infile FILENAME - the input filename. STDIN is used otherwise

• --outfile FILENAME - the output filename. STDOUT is used otherwise

• --css URL - Stylesheet URL

• --index/--noindex - generate an index, or not. The default is to create an index.

• --toplink LINK TEXT - set text for "back to top" links. The default is 'Top'.

## Bugs

See Pod::Xhtml for a list of known bugs in the translator.

## Author

P Kent <cpan _at_ bbc _dot_ co _dot_ uk>

## Copyright

(c) BBC 2004. This program is free software; you can redistribute it and/or modify it under the GNU GPL .

See the file COPYING in this distribution, or [http://www.gnu.org/licenses/gpl.txt](http://www.gnu.org/licenses/gpl.txt)

## See Also

perlpod, Pod::Xhtml