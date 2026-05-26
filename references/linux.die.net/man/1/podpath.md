---
title: "podpath(1): print path to pod - Linux man page"
source: "https://linux.die.net/man/1/podpath"
---

# podpath(1) - Linux man page

## Name

podpath - print the path to the pod

## Description

This is just a front-end that calls either *stdpods* or *pmpath* depending on what it looks like. It works on both regular the standard podpages and the module ones.

## Examples

```
$ podpath Cwd
/usr/local/devperl/lib/5.00554/Cwd.pm
```

It works with alternate installations, too:

```
$ devperl -S podpath perlfunc
/usr/local/devperl/lib/5.00554/pod/perlfunc.pod

$ oldperl -S podpath IO::Handle
/usr/lib/perl5/i386-linux/5.00404/IO/Handle.pm

$ filsperl -S podpath Thread
/usr/local/filsperl/lib/5.00554/i686-linux-thread/Thread.pm
```

## See Also

**[stdpods](https://linux.die.net/man/1/stdpods)** (1), **[pmpath](https://linux.die.net/man/1/pmpath)** (1), **[perlmodlib](https://linux.die.net/man/1/perlmodlib)** (1).

## AUTHORS and COPYRIGHTS

Copyright © 1999 Tom Christiansen.

Copyright © 2006-2008 Mark Leighton Fisher.

This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl "Artistic License". (This is the Perl 5 licensing scheme.)

Please note this is a change from the original pmtools-1.00 (still available on CPAN ), as pmtools-1.00 were licensed only under the Perl "Artistic License".

## Referenced By

**[basepods](https://linux.die.net/man/1/basepods)** (1), **[faqpods](https://linux.die.net/man/1/faqpods)** (1), **[modpods](https://linux.die.net/man/1/modpods)** (1), **[podgrep](https://linux.die.net/man/1/podgrep)** (1), **[pods](https://linux.die.net/man/1/pods)** (1), **[sitepods](https://linux.die.net/man/1/sitepods)** (1)