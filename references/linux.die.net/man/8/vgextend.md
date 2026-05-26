---
title: vgextend(8) - Linux man page
source: "https://linux.die.net/man/8/vgextend"
---

# vgextend(8) - Linux man page

## Name

vgextend - add physical volumes to a volume group

## Synopsis

**vgextend** [ **-A** | **--autobackup** { *y* | *n* }] [ **-d** | **--debug** ] [ **-h** | **-?** | **--help** ] [ **--restoremissing** ] [ **-f** | **--force** ] [ **-t** | **--test** ] [ **-v** | **--verbose** ] [ **PHYSICAL DEVICE OPTIONS** ] *VolumeGroupName* PhysicalDevicePath [ *PhysicalDevicePath* ...]

## Description

vgextend allows you to add one or more initialized physical volumes (see ***[pvcreate](https://linux.die.net/man/8/pvcreate)** (8)* ) to an existing volume group to extend it in size. Moreover, it allows you to re-add a physical volume that has gone missing previously, due to a transient device failure, without re-initialising it. Use **vgextend --restoremissing** to that effect.

If *PhysicalDevicePath* was not previously configured for LVM with ***[pvcreate](https://linux.die.net/man/8/pvcreate)** (8)* , the device will be initialized with the same default values used with ***[pvcreate](https://linux.die.net/man/8/pvcreate)** (8)* . If non-default ***[pvcreate](https://linux.die.net/man/8/pvcreate)** (8)* values are desired, they may be given on the commandline with the same options as ***[pvcreate](https://linux.die.net/man/8/pvcreate)** (8)* . See **PHYSICAL DEVICE OPTIONS** for available options. Note that the restore-related options such as **--restorefile** , **--uuid** and **--physicalvolumesize** are not available. If a restore operation is needed, use ***[pvcreate](https://linux.die.net/man/8/pvcreate)** (8)* and ***[vgcfgrestore](https://linux.die.net/man/8/vgcfgrestore)** (8)* .

## Options

See ***[lvm](https://linux.die.net/man/8/lvm)** (8)* for common options.

## Physical Device Options

The following options are available for initializing physical devices in the volume group. These options are further described in the ***[pvcreate](https://linux.die.net/man/8/pvcreate)** (8)* man page.

**-f** , **--force**
**-y** , **--yes**
**-Z** , **--zero** { ***y*** *| ***n* }***
**--labelsector *sector***
**--metadatasize *size***
**--metadataignore** { ***y*** *| ***n* }***
**--pvmetadatacopies *copies***
**--dataalignment *alignment***
**--dataalignmentoffset *alignment_offset***

## Examples

Extends the existing volume group "vg00" by the new physical volumes (see ***[pvcreate](https://linux.die.net/man/8/pvcreate)** (8)* ) "/dev/sda4" and "/dev/sdn1".

**vgextend vg00 /dev/sda4 /dev/sdn1**

## See Also

***[lvm](https://linux.die.net/man/8/lvm)** (8)* , ***[vgcreate](https://linux.die.net/man/8/vgcreate)** (8)* , ***[vgreduce](https://linux.die.net/man/8/vgreduce)** (8)* , ***[pvcreate](https://linux.die.net/man/8/pvcreate)** (8)*

## Referenced By

**[lvcreate](https://linux.die.net/man/8/lvcreate)** (8), **[vgmerge](https://linux.die.net/man/8/vgmerge)** (8), **[vgsplit](https://linux.die.net/man/8/vgsplit)** (8)