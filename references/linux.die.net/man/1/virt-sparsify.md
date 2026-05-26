---
title: virt-sparsify(1) - Linux man pageTemu
source: "https://linux.die.net/man/1/virt-sparsify"
---

# virt-sparsify(1) - Linux man page

## Name

virt-sparsify - Make a virtual machine disk sparse

## Synopsis

```
virt-sparsify [--options] indisk outdisk
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEjtJt1cXMU_K1pxfyzUq2E&pixel=true) ![img](https://mktimg.kwcdn.com/material-image/674dcf1a-f80a-49e5-a90d-8aa50b1e22fb.png) ">![](https://aimg.kwcdn.com/upload_aimg/material_res/da88290c-664e-470c-be68-ae9ef78ec406.png.slim.png) ![img](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

Virt-sparsify is a tool which can make a virtual machine disk (or any disk image) sparse a.k.a. thin-provisioned. This means that free space within the disk image can be converted back to free space on the host.

Virt-sparsify can locate and sparsify free space in most filesystems (eg. ext2/3/4, btrfs, NTFS , etc.), and also in LVM physical volumes.

Virt-sparsify can also convert between some disk formats, for example converting a raw disk image to a thin-provisioned qcow2 image.

Virt-sparsify can operate on any disk image, not just ones from virtual machines. If a virtual machine has more than one attached disk, you must sparsify each one separately.

**IMPORTANT LIMITATIONS**

• Virt-sparsify does not do in-place modifications. It copies from a source image to a destination image, leaving the source unchanged. *Check that the sparsification was successful before deleting the source image* .

• The virtual machine *must be shut down* before using this tool.

• Virt-sparsify may require up to 2x the virtual size of the source disk image (1 temporary copy + 1 destination image). This is in the worst case and usually much less space is required.

• Virt-sparsify cannot resize disk images. To do that, use **[virt-resize](https://linux.die.net/man/1/virt-resize)** (1).

• Virt-sparsify cannot handle encrypted disks. Libguestfs supports encrypted disks, but encrypted disks themselves cannot be sparsified.

• Virt-sparsify cannot yet sparsify the space between partitions. Note that this space is often used for critical items like bootloaders so it's not really unused.

• Virt-sparsify does not yet know how to sparsify swapspace. It is not safe to do this unless we can be sure there is no hibernation data, so at the moment swap partitions are ignored.
You may also want to read the manual pages for the associated tools **[virt-filesystems](https://linux.die.net/man/1/virt-filesystems)** (1) and **[virt-df](https://linux.die.net/man/1/virt-df)** (1) before starting.

## Examples

Typical usage is:

```
virt-sparsify indisk outdisk
```

which copies "indisk" to "outdisk", making the output sparse. "outdisk" is created, or overwritten if it already exists. The format of the input disk is detected (eg. qcow2) and the same format is used for the output disk.

To convert between formats, use the *--convert* option:

```
virt-sparsify disk.raw --convert qcow2 disk.qcow2
```

Virt-sparsify tries to zero and sparsify free space on every filesystem it can find within the source disk image. You can get it to ignore (don't zero free space on) certain filesystems by doing:

```
virt-sparsify --ignore /dev/sda1 indisk outdisk
```

See **[virt-filesystems](https://linux.die.net/man/1/virt-filesystems)** (1) to get a list of filesystems within a disk image.

## Options

**--help**

: Display help.

**--compress**
: Compress the output file. This *only* works if the output format is "qcow2".

**--convert** raw
**--convert** qcow2
**--convert** [other formats]
: 
  Use "output-format" as the format for the destination image. If this is not specified, then the input format is used.
  
  Supported and known-working output formats are: "raw", "qcow2", "vdi".
  
  You can also use any format supported by the **[qemu-img](https://linux.die.net/man/1/qemu-img)** (1) program, eg. "vmdk", but support for other formats is reliant on qemu.
  
  Specifying the *--convert* option is usually a good idea, because then virt-sparsify doesn't need to try to guess the input format.
  
  For fine-tuning the output format, see: *--compress* , *-o* .

**--debug-gc**
: Debug garbage collection and memory allocation. This is only useful when debugging memory problems in virt-sparsify or the OCaml libguestfs bindings.

**--format** raw
**--format** qcow2
: 
  Specify the format of the input disk image. If this flag is not given then it is auto-detected from the image itself.
  
  If working with untrusted raw-format guest disk images, you should ensure the format is always specified.

**--ignore** filesystem
**--ignore** volgroup
: 
  Ignore the named filesystem. Free space on the filesystem will not be zeroed, but existing blocks of zeroes will still be sparsified.
  
  In the second form, this ignores the named volume group. Use the volume group name without the "/dev/" prefix, eg. *--ignore vg_foo*
  
  You can give this option multiple times.

**--machine-readable**
: This option is used to make the output more machine friendly when being parsed by other programs. See " MACHINE READABLE OUTPUT " below.

**-o** option[,option,...]
: 
  Pass *-o* **option** (s) to the **[qemu-img](https://linux.die.net/man/1/qemu-img)** (1) command to fine-tune the output format. Options available depend on the output format (see *--convert* ) and the installed version of the qemu-img program.
  
  You should use *-o* at most once. To pass multiple options, separate them with commas, eg:
  
  ```
  virt-sparsify --convert qcow2 \
    -o cluster_size=512,preallocation=metadata ...
  ```

**-q**
**--quiet**
: This disables progress bars and other unnecessary output.

**-v**
**--verbose**
: Enable verbose messages for debugging.

**-V**
**--version**
: Display version number and exit.

**-x**

Enable tracing of libguestfs API calls.

## Machine Readable Output

The *--machine-readable* option can be used to make the output more machine friendly, which is useful when calling virt-sparsify from other programs, GUIs etc.

There are two ways to use this option.

Firstly use the option on its own to query the capabilities of the virt-sparsify binary. Typical output looks like this:

```
$ virt-sparsify --machine-readable
virt-sparsify
ntfs
btrfs
```

A list of features is printed, one per line, and the program exits with status 0.

Secondly use the option in conjunction with other options to make the regular program output more machine friendly.

At the moment this means:

1.

Progress bar messages can be parsed from stdout by looking for this regular expression:
: 
  ```
  ^[0-9]+/[0-9]+$
  ```

2.

The calling program should treat messages sent to stdout (except for progress bar messages) as status messages. They can be logged and/or displayed to the user.

3.

The calling program should treat messages sent to stderr as error messages. In addition, virt-sparsify exits with a non-zero status code if there was a fatal error.
All versions of virt-sparsify have supported the *--machine-readable* option.

## Exit Status

This program returns 0 if successful, or non-zero if there was an error.

## Environment Variables

TMPDIR

: 
  Location of the temporary directory used for the potentially large temporary overlay file.
  
  You should ensure there is enough free space in the worst case for a full copy of the source disk ( *virtual* size), or else set $TMPDIR to point to another directory that has enough space.
  
  This defaults to "/tmp".
  
  Note that if $TMPDIR is a tmpfs (eg. if "/tmp" is on tmpfs, or if you use "TMPDIR=/dev/shm"), tmpfs defaults to a maximum size of *half* of physical RAM . If virt-sparsify exceeds this, it will hang. The solution is either to use a real disk, or to increase the maximum size of the tmpfs mountpoint, eg:
  
  ```
  mount -o remount,size=10G /tmp
  ```

For other environment variables, see " ENVIRONMENT VARIABLES " in **[guestfs](https://linux.die.net/man/3/guestfs)** (3).

## See Also

**[virt-filesystems](https://linux.die.net/man/1/virt-filesystems)** (1), **[virt-df](https://linux.die.net/man/1/virt-df)** (1), **[virt-resize](https://linux.die.net/man/1/virt-resize)** (1), **[virt-rescue](https://linux.die.net/man/1/virt-rescue)** (1), **[guestfs](https://linux.die.net/man/3/guestfs)** (3), **[guestfish](https://linux.die.net/man/1/guestfish)** (1), **[truncate](https://linux.die.net/man/1/truncate)** (1), **[fallocate](https://linux.die.net/man/1/fallocate)** (1), **[qemu-img](https://linux.die.net/man/1/qemu-img)** (1), [http://libguestfs.org/](http://libguestfs.org/).

## Author

Richard W.M. Jones [http://people.redhat.com/~rjones/](http://people.redhat.com/~rjones/)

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

**[guestfs-recipes](https://linux.die.net/man/1/guestfs-recipes)** (1), **[guestfs-testing](https://linux.die.net/man/1/guestfs-testing)** (1), **[virt-sysprep](https://linux.die.net/man/1/virt-sysprep)** (1)