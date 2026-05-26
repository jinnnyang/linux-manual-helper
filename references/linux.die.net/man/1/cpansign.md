---
title: "cpansign(1): CPAN signature management utility - Linux man page"
source: "https://linux.die.net/man/1/cpansign"
---

# cpansign(1) - Linux man page

## Name

cpansign - CPAN signature management utility

## Synopsis

```
% cpansign              # verify an existing SIGNATURE, or
                        # make a new one if none exists

% cpansign file.par     # verify or sign a PAR file

% cpansign sign         # make signature; overwrites existing one
% cpansign -s           # same thing

% cpansign verify       # verify a signature
% cpansign -v           # same thing
% cpansign -v --skip    # ignore files in MANIFEST.SKIP

% cpansign help         # display this documentation
% cpansign -h           # same thing
```

## Description

This utility lets you create and verify SIGNATURE files.

## See Also

Module::Signature

## Authors

Audrey Tang <[autrijus@autrijus.org](mailto:autrijus@autrijus.org)>

## Copyright

Copyright 2002, 2003, 2006 by Audrey Tang.

This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.

See <[http://www.perl.com/perl/misc/Artistic.html](http://www.perl.com/perl/misc/Artistic.html)>