---
title: "pkaction(1): details about registered action - Linux man page"
source: "https://linux.die.net/man/1/pkaction"
---

# pkaction(1) - Linux man page

## Name

pkaction - Get details about a registered action

## Synopsis

**pkaction** [ **--version** ] [ **--help** ]

**pkaction** [ **--verbose** ]
**pkaction --action-id** *action* [ **--verbose** ]

## Description

**pkaction** is used to obtain information about registered PolicyKit actions. If called with **--action-id** then all actions are displayed. Otherwise the action *action* . If called without the **--verbose** option only the name of the action is shown. Otherwise details about the actions are shown.

## Return Value

On success **pkaction** returns 0. Otherwise a non-zero value is returned and a diagnostic message is printed on standard error.

## Author

Written by David Zeuthen [davidz@redhat.com](mailto:davidz@redhat.com) with a lot of help from many others.

## Bugs

Please send bug reports to either the distribution or the polkit-devel mailing list, see the link **[http://lists.freedesktop.org/mailman/listinfo/polkit-devel](http://lists.freedesktop.org/mailman/listinfo/polkit-devel)** on how to subscribe.

## See Also

**[polkit](https://linux.die.net/man/8/polkit)** (8), **[pkcheck](https://linux.die.net/man/1/pkcheck)** (1), **[pkexec](https://linux.die.net/man/1/pkexec)** (1)