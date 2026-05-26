---
title: stdpods(1) - Linux man page
source: "https://linux.die.net/man/1/stdpods"
---

# stdpods(1) - Linux man page

## Name

stdpods - print out the paths to the modules that came with Perl

## Description

This program shows the paths to module pods that are *not* in the *site_perl* directories. This is the documentation that came with the standard system.

## Examples

```
$ podgrep closure `stdpods`
```

## See Also

**[podgrep](https://linux.die.net/man/1/podgrep)** (1), **[faqpods](https://linux.die.net/man/1/faqpods)** (1), **[modpods](https://linux.die.net/man/1/modpods)** (1), **[pods](https://linux.die.net/man/1/pods)** (1), **[podpath](https://linux.die.net/man/1/podpath)** (1), and **sitepod** (1).

## AUTHORS and COPYRIGHTS

Copyright © 1999 Tom Christiansen.

Copyright © 2006-2008 Mark Leighton Fisher.

This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl "Artistic License". (This is the Perl 5 licensing scheme.)

Please note this is a change from the original pmtools-1.00 (still available on CPAN ), as pmtools-1.00 were licensed only under the Perl "Artistic License".