---
title: faqpods(1) - Linux man page
source: "https://linux.die.net/man/1/faqpods"
---

# faqpods(1) - Linux man page

## Name

faqpods - print out pod paths for the standard perl faqs

## Description

This program uses your configuration's "installprivlib" directory to look up the full paths to those pod pages. Any files in that directory whose names start in "perlfaq" will be printed to the standard output, one per line. This is normally used in backticks to produce a list of filenames for other commands.

## Examples

```
$ podgrep typeglob `faqpods`
....
```

You can also run this using alternate perl binaries, like so:

```
$ podgrep -i thread `filsperl faqpods`
....
```

## See Also

**[basepods](https://linux.die.net/man/1/basepods)** (1), **[modpods](https://linux.die.net/man/1/modpods)** (1), **[pods](https://linux.die.net/man/1/pods)** (1), **sitepod** (1), **[podpath](https://linux.die.net/man/1/podpath)** (1), and **stdpod** (1).

## AUTHORS and COPYRIGHTS

Copyright © 1999 Tom Christiansen.

Copyright © 2006-2008 Mark Leighton Fisher.

This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl "Artistic License". (This is the Perl 5 licensing scheme.)

Please note this is a change from the original pmtools-1.00 (still available on CPAN ), as pmtools-1.00 were licensed only under the Perl "Artistic License".

## Referenced By

**[podgrep](https://linux.die.net/man/1/podgrep)** (1), **[sitepods](https://linux.die.net/man/1/sitepods)** (1), **[stdpods](https://linux.die.net/man/1/stdpods)** (1)