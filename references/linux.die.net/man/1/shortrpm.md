---
title: shortrpm(1) - Linux man page
source: "https://linux.die.net/man/1/shortrpm"
---

# shortrpm(1) - Linux man page

## Name

**shortrpm** - Short-circuit binary RPM package build

## Synopsis

**shortrpm** [ **--bb** ] [ **---short-circuit** ] [ *rpmbuild options* ]

: 
  ## Description

**shortrpm** tricks **rpmbuild** (1) into thinking certain scriptlets in SPEC file are empty, effectively skipping their run and proceeding to build the binary package from files from previous %install scriptlet run in BuildRoot. The trickery only takes place if both *-bb* and *--short-circuit* options are specified.

See **rpmbuild** (1) manual for descriptions of all options.

## Bugs

Line numbers in eventual error messages may not correspond to actual line numbers in SPEC file.

**[open](https://linux.die.net/man/3/open)** (3) function is overriden for rpmbuild's children as well.

If **rpmbuild** (1) crashes when using **shortrpm** please do not send problem report to RPM developers unless you can reproduce the problem with clean RPM as well.

## Authors

**shortrpm** was written by Lubomir Rintel <[lkundrak@v3.sk](mailto:lkundrak@v3.sk)>.

Latest version can be obtained from <[http://v3.sk/~lkundrak/shortrpm](http://v3.sk/~lkundrak/shortrpm)>.

BSD April 27, 2009 BSD