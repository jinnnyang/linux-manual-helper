---
title: selabel_stats(3) - Linux man page
source: "https://linux.die.net/man/3/selabel_stats"
---

# selabel_stats(3) - Linux man page

## Name

selabel_stats - obtain SELinux labeling statistics.

## Synopsis

**#include <selinux/selinux.h>**

**#include <selinux/label.h>**

**void selabel_lookup(struct selabel_handle *** *hnd* **);**

## Description

**selabel_stats** causes zero or more messages to be printed containing backend-specific information about number of queries performed, number of unused entries, or other operational information.

The messages are printed to standard error by default; a custom logging function can be provided via ***[selinux_set_callback](https://linux.die.net/man/3/selinux_set_callback)** (3)* .

## Return Value

None.

## Errors

None.

## Author

Eamon Walsh <[ewalsh@tycho.nsa.gov](mailto:ewalsh@tycho.nsa.gov)>

## See Also

***[selabel_open](https://linux.die.net/man/3/selabel_open)** (3)* , ***[selabel_lookup](https://linux.die.net/man/3/selabel_lookup)** (3)* , ***[selinux_set_callback](https://linux.die.net/man/3/selinux_set_callback)** (3)* , ***[selinux](https://linux.die.net/man/8/selinux)** (8)*

## Referenced By

**[selabel_db](https://linux.die.net/man/5/selabel_db)** (5), **[selabel_file](https://linux.die.net/man/5/selabel_file)** (5), **[selabel_media](https://linux.die.net/man/5/selabel_media)** (5), **[selabel_x](https://linux.die.net/man/5/selabel_x)** (5)