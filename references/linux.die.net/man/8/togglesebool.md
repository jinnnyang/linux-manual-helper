---
title: togglesebool(8) - Linux man page
source: "https://linux.die.net/man/8/togglesebool"
---

# togglesebool(8) - Linux man page

## Name

togglesebool - flip the current value of a SELinux boolean

## Synopsis

**togglesebool boolean...**

## Description

**togglesebool** flips the current value of a list of booleans. If the value is currently a 1, then it will be changed to a 0 and vice versa. Only the "in memory" values are changed; the boot-time settings are unaffected.

## Author

This man page was written by Steve Grubb <[sgrubb@redhat.com](mailto:sgrubb@redhat.com)>

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)* , ***[booleans](https://linux.die.net/man/8/booleans)** (8)* , ***[getsebool](https://linux.die.net/man/8/getsebool)** (8)* , ***[setsebool](https://linux.die.net/man/8/setsebool)** (8)*

## Referenced By

**[security_set_boolean](https://linux.die.net/man/3/security_set_boolean)** (3)