---
title: febootstrap-install(8) - Linux man page
source: "https://linux.die.net/man/8/febootstrap-install"
---

# febootstrap-install(8) - Linux man page

## Name

febootstrap-install - Install a file in an febootstrap root filesystem

## Synopsis

```
febootstrap-install ROOT LOCALFILE TARGETPATH MODE OWNER[.GROUP]
```

## Description

This can be used to safely install a new file in an febootstrap root filesystem.

Just copying a file in isn't usually safe, for reasons which are to do with the **fakeroot** (8) command.

## Example

```
febootstrap-install initramfs new-fstab /etc/fstab ugo=rw root.root
```

## See Also

**[febootstrap](https://linux.die.net/man/8/febootstrap)** (8), **[febootstrap-run](https://linux.die.net/man/8/febootstrap-run)** (8), **fakeroot** (1), **[fakechroot](https://linux.die.net/man/1/fakechroot)** (1).

## Authors

Richard W.M. Jones <rjones @ redhat . com>

## Copyright

(C) Copyright 2009 Red Hat Inc., <[http://people.redhat.com/~rjones/febootstrap](http://people.redhat.com/~rjones/febootstrap)>.

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY ; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE . See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA .