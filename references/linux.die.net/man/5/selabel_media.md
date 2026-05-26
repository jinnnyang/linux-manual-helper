---
title: selabel_media(5) - Linux man page
source: "https://linux.die.net/man/5/selabel_media"
---

# selabel_media(5) - Linux man page

## Name

selabel_media - userspace SELinux labeling interface: media contexts backend.

## Synopsis

**#include <selinux/selinux.h>**

**#include <selinux/label.h>**

**int selabel_lookup(struct selabel_handle *** *hnd* **,**

**security_context_t *** *context* **,**

**const char *** *device_name* **, int** *unused* **);**

## Description

The media contexts backend maps from media device names such as "cdrom" or "floppy" into security contexts. It is used to find the appropriate context for establishing context mounts on these devices.

The integer lookup argument is currently unused and should be set to zero.

## Options

In addition to the global options described in **[selabel_open](https://linux.die.net/man/3/selabel_open)** (3), this backend recognizes the following options:

**SELABEL_OPT_PATH**
: A non-null value for this option specifies a path to a file that will be opened in lieu of the standard media contexts file.

## See Also

**[selabel_open](https://linux.die.net/man/3/selabel_open)** (3), **[selabel_lookup](https://linux.die.net/man/3/selabel_lookup)** (3), **[selabel_stats](https://linux.die.net/man/3/selabel_stats)** (3), **[selinux](https://linux.die.net/man/8/selinux)** (8)