---
title: "umount(8): unmount file systems - Linux man page"
source: "https://linux.die.net/man/8/umount"
---

# umount(8) - Linux man page

## Name

umount - unmount file systems

## Synopsis

**umount** [ **-hV** ]

**umount -a** [ **-dflnrv** ] [ **-t** *vfstype* ] [ **-O** *options* ]  
**umount** [ **-dflnrv** ] { *dir* | *device* }...

## Description

The **umount** command detaches the file **system** (s) mentioned from the file hierarchy. A file system is specified by giving the directory where it has been mounted. Giving the special device on which the file system lives may also work, but is obsolete, mainly because it will fail in case this device was mounted on more than one directory.

Note that a file system cannot be unmounted when it is 'busy' - for example, when there are open files on it, or when some process has its working directory there, or when a swap file on it is in use. The offending process could even be **umount** itself - it opens libc, and libc in its turn may open for example locale files. A lazy unmount avoids this problem.

Options for the **umount** command:

**-V**
: Print version and exit.

**-h**
: Print help message and exit.

**-v**
: Verbose mode.

**-n**
: Unmount without writing in */etc/mtab* .

**-r**
: In case unmounting fails, try to remount read-only.

**-d**
: In case the unmounted device was a loop device, also free this loop device.

**-i**
: Don't call the /sbin/umount.<filesystem> helper even if it exists. By default /sbin/umount.<filesystem> helper is called if one exists.

**-a**
: All of the file systems described in */etc/mtab* are unmounted. (With **umount** version 2.7 and later: the *proc* filesystem is not unmounted.)

**-t** *vfstype*
: Indicate that the actions should only be taken on file systems of the specified type. More than one type may be specified in a comma separated list. The list of file system types can be prefixed with **no** to specify the file system types on which no action should be taken.

**-O** *options*
: Indicate that the actions should only be taken on file systems with the specified options in */etc/fstab* . More than one option type may be specified in a comma separated list. Each option can be prefixed with **no** to specify options for which no action should be taken.

**-f**
: Force unmount (in case of an unreachable NFS system). (Requires kernel 2.1.116 or later.)

**-l**
: Lazy unmount. Detach the filesystem from the filesystem hierarchy now, and cleanup all references to the filesystem as soon as it is not busy anymore. (Requires kernel 2.4.11 or later.)

**--no-canonicalize**
: Don't canonicalize paths. For more details about this option see the *****[mount](https://linux.die.net/man/8/mount)** (8)*** man page.

**--fake**
: Causes everything to be done except for the actual system call; this ''fakes'' unmounting the filesystem. It can be used to remove entries from */etc/mtab* that were unmounted earlier with the -n option.

## the Loop Device

The **umount** command will free the loop device (if any) associated with the mount, in case it finds the option 'loop=...' in */etc/mtab* , or when the -d option was given. Any pending loop devices can be freed using 'losetup -d', see ***[losetup](https://linux.die.net/man/8/losetup)** (8)* .

## Notes

The syntax of external umount helpers is:

**/sbin/umount.** *<suffix>* { *dir* | *device* } [ **-nlfvr** ] [ **-t** *type.subtype* ]

where the <suffix> is filesystem type or a value from "uhelper=" mtab option. The -t option is used for filesystems with subtypes support (for example /sbin/mount.fuse -t fuse.sshfs).

The uhelper (unprivileged umount helper) is possible to used when non-root user wants to umount a mountpoint which is not defined in the /etc/fstab file (e.g devices mounted by HAL).

## Files

*/etc/mtab*

table of mounted file systems

## See Also

***[umount](https://linux.die.net/man/2/umount)** (2)* , ***[mount](https://linux.die.net/man/8/mount)** (8)* , ***[losetup](https://linux.die.net/man/8/losetup)** (8)* .

## History

A **umount** command appeared in Version 6 AT&T UNIX.

## Availability

The umount command is part of the util-linux-ng package and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

## Referenced By

**[amd](https://linux.die.net/man/8/amd)** (8), **[archivemount](https://linux.die.net/man/1/archivemount)** (1), **[auto.master](https://linux.die.net/man/5/auto.master)** (5), **[auto.master.v5](https://linux.die.net/man/5/auto.master.v5)** (5), **[blkdeactivate](https://linux.die.net/man/8/blkdeactivate)** (8), **[davfs2.conf](https://linux.die.net/man/5/davfs2.conf)** (5), **[eject](https://linux.die.net/man/1/eject)** (1), **[fstab](https://linux.die.net/man/5/fstab)** (5), **[gfs2_mount](https://linux.die.net/man/8/gfs2_mount)** (8), **[gfs_mount](https://linux.die.net/man/8/gfs_mount)** (8), **[gkrellm](https://linux.die.net/man/1/gkrellm)** (1), **[gnome-mount](https://linux.die.net/man/1/gnome-mount)** (1), **[hlfsd](https://linux.die.net/man/8/hlfsd)** (8), **[mkbiarch](https://linux.die.net/man/8/mkbiarch)** (8), **[mount](https://linux.die.net/man/2/mount)** (2), **[mount.davfs](https://linux.die.net/man/8/mount.davfs)** (8), **[mount.gfs2](https://linux.die.net/man/8/mount.gfs2)** (8), **[nfs](https://linux.die.net/man/5/nfs)** (5), **[pivot_root](https://linux.die.net/man/8/pivot_root)** (8), **[pumount](https://linux.die.net/man/1/pumount)** (1), **[umount.cifs](https://linux.die.net/man/8/umount.cifs)** (8), **[umount.davfs](https://linux.die.net/man/8/umount.davfs)** (8), **[umount.nfs4](https://linux.die.net/man/8/umount.nfs4)** (8), **[xfs_repair](https://linux.die.net/man/8/xfs_repair)** (8)