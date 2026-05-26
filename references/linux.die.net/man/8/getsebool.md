---
title: "getsebool(8): SELinux boolean value - Linux man page"
source: "https://linux.die.net/man/8/getsebool"
---

# getsebool(8) - Linux man page

## Name

getsebool - get SELinux boolean **value** (s)

## Synopsis

**getsebool** *[-a] [boolean]*

## Description

**getsebool** reports where a particular SELinux boolean or all SELinux booleans are on or off In certain situations a boolean can be in one state with a pending change to the other state. getsebool will report this as a pending change. The pending value indicates the value that will be applied upon the next boolean commit.

The setting of boolean values occurs in two stages; first the pending value is changed, then the booleans are committed, causing their active values to become their pending values. This allows a group of booleans to be changed in a single transaction, by setting all of their pending values as desired and then committing once.

## Options

**-a**
: Show all SELinux booleans.

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)* , ***[setsebool](https://linux.die.net/man/8/setsebool)** (8)* , ***[booleans](https://linux.die.net/man/8/booleans)** (8)*

## Author

This manual page was written by Dan Walsh <[dwalsh@redhat.com](mailto:dwalsh@redhat.com)>. The program was written by Tresys Technology.

## Referenced By

**[security_set_boolean](https://linux.die.net/man/3/security_set_boolean)** (3), **[togglesebool](https://linux.die.net/man/8/togglesebool)** (8)