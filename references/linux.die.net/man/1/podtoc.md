---
title: "podtoc(1): outline of pods - Linux man page"
source: "https://linux.die.net/man/1/podtoc"
---

# podtoc(1) - Linux man page

## Name

podtoc - show outline of pods

## Description

This program shows the structure of one or more pod documents.

## Examples

```
$ podtoc `pmpath CGI`
 NAME
 SYNOPSIS
 ABSTRACT
 DESCRIPTION
     PROGRAMMING STYLE
     CALLING CGI.PM ROUTINES
     *  1. Use another name for the argument, if one is available.  For
        example, -value is an alias for -values.
     *  2. Change the capitalization, e.g. -Values
(etc)
```

## See Also

**[pod2man](https://linux.die.net/man/1/pod2man)** (1), **[perlpod](https://linux.die.net/man/1/perlpod)** (1).

## AUTHORS and COPYRIGHTS

Copyright © 1999 Tom Christiansen.

Copyright © 2006-2008 Mark Leighton Fisher.

This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl "Artistic License". (This is the Perl 5 licensing scheme.)

Please note this is a change from the original pmtools-1.00 (still available on CPAN ), as pmtools-1.00 were licensed only under the Perl "Artistic License".