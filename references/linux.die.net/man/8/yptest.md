---
title: "yptest(8): test NIS config - Linux man page"
source: "https://linux.die.net/man/8/yptest"
---

# yptest(8) - Linux man page

## Name

yptest - test NIS configuration

## Synopsys

**yptest [** -q] [ **-d *domain*** ] [ **-h *host*** ] [ **-m *map*** ] [ **-u *user*** ]

## Description

**yptest** calls various NIS functions to check if the NIS configuration is correct and works as expected.

## Options

**-q**
: Be quiet, don't print messages

**-d** *domainname*
: Specify a domain other than the default domain as returned by ***[domainname](https://linux.die.net/man/1/domainname)** (1)* . This option is not supported by all tests.

**-h** *hostname*
: Query ypserv on *hostname* instead of the currently used one. This option is not supported by all tests.

**-m** *map*
: Use the map *map* for the tests instead of *passwd.byname.* This option should be used if the default map does not exist.

**-u** *user*
: Use the account *user* instead of *nobody.* This option should be used if the *nobody* account does not exist in the map used for testing ( *passwd.byname* or the one given with the **-m** option).

## See Also

***domainname** (8)* , ***[ypbind](https://linux.die.net/man/8/ypbind)** (8)* , ***ypcat** (8)* , ***[ypmatch](https://linux.die.net/man/1/ypmatch)** (1)* , ***[ypserv](https://linux.die.net/man/8/ypserv)** (8)* , ***[yppoll](https://linux.die.net/man/8/yppoll)** (8)* , ***[ypwhich](https://linux.die.net/man/1/ypwhich)** (1)*

## Author

**yptest** is part of the **yp-tools** package, which was written by Thorsten Kukuk <[kukuk@suse.de](mailto:kukuk@suse.de)>.