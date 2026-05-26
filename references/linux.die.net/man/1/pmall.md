---
title: "pmall(1): all installed versions/descs - Linux man page"
source: "https://linux.die.net/man/1/pmall"
---

# pmall(1) - Linux man page

## Name

pmall - show all installed versions and descs

## Synopsis

```
pmall [-d] [-w] [-a] [-s]
```

pmall - show all installed versions and descs

## Description

This program runs through all your installed modules and tells you what they're for and what version number they are at.

The following options are honored:

-v

give debug info

-w

warn about missing descriptions on modules

-a

include relative paths

-s

sort output within each directory

## Historical Note

This program used to be called *pmdesc* and is included in *The Perl Cookbook* under that name. However, that name has been usurped by a simpler program.

For example, to find the versions of what is in your site-specific directory, the simpler *pmdesc* might be preferred:

```
$ pmdesc `pminst -s | perl -lane 'print $F[1] if $F[0] =~ /site/'`
XML::Parser::Expat (2.19) - Lowlevel access to James Clark's expat XML parser
XML::Parser (2.19) - A perl module for parsing XML documents
```

## Known Bugs

This program takes a long time to run.

Some modules don't work right ( CPAN .pm, ExtUtils) because of noisy things they do at compile time or poor formatting of the pod.

## See Also

**[pmdesc](https://linux.die.net/man/1/pmdesc)** (1) **[pmvers](https://linux.die.net/man/1/pmvers)** (1)

## AUTHORS and COPYRIGHTS

Copyright © 1999 Tom Christiansen.

Copyright © 2006-2008 Mark Leighton Fisher.

This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl "Artistic License". (This is the Perl 5 licensing scheme.)

Please note this is a change from the original pmtools-1.00 (still available on CPAN ), as pmtools-1.00 were licensed only under the Perl "Artistic License".