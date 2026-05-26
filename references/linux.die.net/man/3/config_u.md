---
title: config_u(3) - Linux man page
source: "https://linux.die.net/man/3/config_u"
---

# config_u(3) - Linux man page

## Name

Config_u - compile Mac OS X modules as Universal binaries

## Synopsis

```
perl -MConfig_u Makefile.PL
make
make test
make install
```

with CPAN .pm/CPANPLUS.pm

```
set PERL5OPT=-MConfig_u
cpanp
```

## Description

This module is only useful at Makefile.PL invocation time. It modifies some %Config values allowing compilation of Perl XS modules as Universal binaries. Note that the safest way to build Universal binaries is to compile the modules separately and then use **lipo** (1) to merge the resulting .bundle files.

## Author

Mattia Barbon <[mbarbon@cpan.org](mailto:mbarbon@cpan.org)>