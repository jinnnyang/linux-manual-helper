---
title: "autofs(8): Control Script for automounter - Linux man page"
source: "https://linux.die.net/man/8/autofs"
---

# autofs(8) - Linux man page

## Name

/etc/rc.d/init.d/autofs - Control Script for automounter

## Synopsis

**/etc/rc.d/init.d/autofs** *start|stop|restart|reload|status*

## Description

**autofs** control the operation of the ***[automount](https://linux.die.net/man/8/automount)** (8)* daemons running on the Linux system. Usually **autofs** is invoked at system boot time with the *start* parameter and at shutdown time with the *stop* parameter. The **autofs** script can also manually be invoked by the system administrator to shut down, restart or reload the automounters.

## Operation

**autofs** will consult a configuration file */etc/auto.master* (see ***[auto.master](https://linux.die.net/man/5/auto.master)** (5)* ) by default to find mount points on the system. For each of those mount points ***[automount](https://linux.die.net/man/8/automount)** (8)* will mount and start a thread, with the appropriate parameters, to manage the mount point.

**/etc/rc.d/init.d/autofs reload** will check the current auto.master map against running daemons. It will kill those daemons whose entries have changed and then start daemons for new or changed entries.

If a map is modified then the change will become effective immediately. If the *auto.master* map is modified then the **autofs** script must be rerun to activate the changes.

**/etc/rc.d/init.d/autofs status** will display the status of, ***[automount](https://linux.die.net/man/8/automount)** (8)* ,running or not.

## See Also

***[automount](https://linux.die.net/man/8/automount)** (8)* , ***[autofs](https://linux.die.net/man/5/autofs)** (5)* , ***[auto.master](https://linux.die.net/man/5/auto.master)** (5)* . ***[autofs_ldap_auth.conf](https://linux.die.net/man/5/autofs_ldap_auth.conf)** (5)*

## Author

This manual page was written by Christoph Lameter <[chris@waterf.org](mailto:chris@waterf.org)>, for the Debi GNU/Linux system. Edited by H. Peter Anvin <[hpa@transmeta.com](mailto:hpa@transmeta.com)>.