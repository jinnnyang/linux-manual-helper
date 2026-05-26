---
title: restorecond(8) - Linux man page
source: "https://linux.die.net/man/8/restorecond"
---

# restorecond(8) - Linux man page

## Name

restorecond - daemon that watches for file creation and then sets the

default SELinux file context

## Synopsis

**restorecond [-d] [-f restorecond_file ] [-u] [-v]**

## Description

This manual page describes the **restorecond** program.

This daemon uses inotify to watch files listed in the /etc/selinux/restorecond.conf, when they are created, this daemon will make sure they have the correct file context associated with the policy.

## Options

**-d**
: Turns on debugging mode. Application will stay in the foreground and lots of debugs messages start printing.

**-f restorecond_file**
: Use alternative restorecond.conf file.

**-u**
: Turns on user mode. Runs restorecond in the user session and reads /etc/selinux/restorecond_user.conf. Uses dbus to make sure only one restorecond is running per user session.

**-v**
: Turns on verbose debugging. (Report missing files)

## Author

This man page and program was written by Dan Walsh <[dwalsh@redhat.com](mailto:dwalsh@redhat.com)>.

## Files

/etc/selinux/restorecond.conf

/etc/selinux/restorecond_user.conf

## See Also

***[restorecon](https://linux.die.net/man/8/restorecon)** (8)* ,

## Referenced By

**[restorecond_selinux](https://linux.die.net/man/8/restorecond_selinux)** (8)