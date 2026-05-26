---
title: sitepods(1) - Linux man page
source: "https://linux.die.net/man/1/sitepods"
---

# sitepods(1) - Linux man page

## Name

sitepods - print out the paths to the modules that this site added

## Description

This program shows the paths to module pods that are in the *site_perl* directories.

## Examples

```
$ sitepods
/usr/local/devperl/lib/site_perl/5.00554/i686-linux/XML/Parser/Expat.pm
/usr/local/devperl/lib/site_perl/5.00554/i686-linux/XML/Parser.pm
```

You can also run this using alternate perl binaries, like so:

```
$ oldperl -S sitepods
....
```

## See Also

**[faqpods](https://linux.die.net/man/1/faqpods)** (1), **[modpods](https://linux.die.net/man/1/modpods)** (1), **[pods](https://linux.die.net/man/1/pods)** (1), **[podpath](https://linux.die.net/man/1/podpath)** (1), and **stdpod** (1).

## AUTHORS and COPYRIGHTS

Copyright © 1999 Tom Christiansen.

Copyright © 2006-2008 Mark Leighton Fisher.

This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl "Artistic License". (This is the Perl 5 licensing scheme.)

Please note this is a change from the original pmtools-1.00 (still available on CPAN ), as pmtools-1.00 were licensed only under the Perl "Artistic License".

## Referenced By

**[podgrep](https://linux.die.net/man/1/podgrep)** (1)