---
title: virt-copy-out(1) - Linux man page
source: "https://linux.die.net/man/1/virt-copy-out"
---

# virt-copy-out(1) - Linux man page

## Name

virt-copy-out - Copy files and directories out of a virtual machine disk image.

## Synopsis

```
virt-copy-out -a disk.img /file|dir [/file|dir ...] localdir

virt-copy-out -d domain /file|dir [/file|dir ...] localdir
```

## Description

"virt-copy-out" copies files and directories out of a virtual machine disk image or named libvirt domain.

You can give one of more filenames and directories on the command line. Directories are copied out recursively.

## Examples

Download the home directories from a virtual machine:

```
mkdir homes
virt-copy-out -d MyGuest /home homes
```

## Just A Shell Script Wrapper Around Guestfish

This command is just a simple shell script wrapper around the **[guestfish](https://linux.die.net/man/1/guestfish)** (1) "copy-out" command. For anything more complex than a trivial copy, you are probably better off using guestfish directly.

## Options

Since the shell script just passes options straight to guestfish, read **[guestfish](https://linux.die.net/man/1/guestfish)** (1) to see the full list of options.

## See Also

**[guestfish](https://linux.die.net/man/1/guestfish)** (1), **[virt-cat](https://linux.die.net/man/1/virt-cat)** (1), **[virt-copy-in](https://linux.die.net/man/1/virt-copy-in)** (1), **[virt-edit](https://linux.die.net/man/1/virt-edit)** (1), **[virt-tar-in](https://linux.die.net/man/1/virt-tar-in)** (1), **[virt-tar-out](https://linux.die.net/man/1/virt-tar-out)** (1), [http://libguestfs.org/](http://libguestfs.org/).

## Authors

Richard W.M. Jones ("rjones at redhat dot com")

## Copyright

Copyright © 2011-2012 Red Hat Inc.

## License

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY ; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE . See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA .

## Bugs

To get a list of bugs against libguestfs, use this link: [https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&product=Virtualization+Tools](https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&product=Virtualization+Tools)

To report a new bug against libguestfs, use this link: [https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&product=Virtualization+Tools](https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&product=Virtualization+Tools)

When reporting a bug, please supply:

• The version of libguestfs.

• Where you got libguestfs (eg. which Linux distro, compiled from source, etc)

• Describe the bug accurately and give a way to reproduce it.

• Run **[libguestfs-test-tool](https://linux.die.net/man/1/libguestfs-test-tool)** (1) and paste the **complete, unedited** output into the bug report.

## Referenced By

**[guestfs](https://linux.die.net/man/3/guestfs)** (3), **[guestfs-recipes](https://linux.die.net/man/1/guestfs-recipes)** (1), **[guestfs-testing](https://linux.die.net/man/1/guestfs-testing)** (1), **[virt-ls](https://linux.die.net/man/1/virt-ls)** (1), **[virt-tar](https://linux.die.net/man/1/virt-tar)** (1)