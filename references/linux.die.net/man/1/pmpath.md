---
title: "pmpath(1): full path to perl module - Linux man page"
source: "https://linux.die.net/man/1/pmpath"
---

# pmpath(1) - Linux man page

## Name

pmpath - show full path to a perl module

## Synopsis

pmpath module ...

## Description

For each module name given as an argument, produces its full path on the standard output, one per line.

## Examples

```
$ pmpath CGI
/usr/local/devperl/lib/5.00554/CGI.pm

$ filsperl -S pmpath IO::Socket CGI::Carp
/usr/local/filsperl/lib/5.00554/i686-linux-thread/IO/Socket.pm
/usr/local/filsperl/lib/5.00554/CGI/Carp.pm

$ oldperl -S pmpath CGI CGI::Imagemap
/usr/lib/perl5/CGI.pm
/usr/lib/perl5/site_perl/CGI/Imagemap.pm
```

## See Also

**[pmdesc](https://linux.die.net/man/1/pmdesc)** (1), **[pmvers](https://linux.die.net/man/1/pmvers)** (1), **[pmcat](https://linux.die.net/man/1/pmcat)** (1).

## AUTHORS and COPYRIGHTS

Copyright © 1999 Tom Christiansen.

Copyright © 2006-2008 Mark Leighton Fisher.

This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl "Artistic License". (This is the Perl 5 licensing scheme.)

Please note this is a change from the original pmtools-1.00 (still available on CPAN ), as pmtools-1.00 were licensed only under the Perl "Artistic License".

## Referenced By

**[pmls](https://linux.die.net/man/1/pmls)** (1), **[podgrep](https://linux.die.net/man/1/podgrep)** (1), **[podpath](https://linux.die.net/man/1/podpath)** (1)