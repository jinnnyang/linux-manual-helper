---
title: "vgreduce(8): reduce volume group - Linux man page"
source: "https://linux.die.net/man/8/vgreduce"
---

# vgreduce(8) - Linux man page

## Name

vgreduce - reduce a volume group

## Synopsis

**vgreduce** [ **-a** | **--all** ] [ **-A** | **--autobackup** { *y* | *n* }] [ **-d** | **--debug** ] [ **-h** | **-?** | **--help** ] [ **--removemissing** ] [ **-t** | **--test** ] [ **-v** | **--verbose** ] *VolumeGroupName* [ *PhysicalVolumePath* ...]

## Description

vgreduce allows you to remove one or more unused physical volumes from a volume group.

## Options

See ***[lvm](https://linux.die.net/man/8/lvm)** (8)* for common options.

**-a** , **--all**
: Removes all empty physical volumes if none are given on command line.

**--removemissing**
: 
  Removes all missing physical volumes from the volume group, if there are no logical volumes allocated on those. This resumes normal operation of the volume group (new logical volumes may again be created, changed and so on).
  
  If this is not possible (there are logical volumes referencing the missing physical volumes) and you cannot or do not want to remove them manually, you can run this option with **--force** to have **vgreduce** remove any partial LVs.
  
  Any logical volumes and dependent snapshots that were partly on the missing disks get removed completely. This includes those parts that lie on disks that are still present.
  
  If your logical volumes spanned several disks including the ones that are lost, you might want to try to salvage data first by activating your logical volumes with **--partial** as described in ***[lvm](https://linux.die.net/man/8/lvm)** (8)* .

## See Also

***[lvm](https://linux.die.net/man/8/lvm)** (8)* , ***[vgextend](https://linux.die.net/man/8/vgextend)** (8)*

## Referenced By

**[lvreduce](https://linux.die.net/man/8/lvreduce)** (8), **[pvremove](https://linux.die.net/man/8/pvremove)** (8), **[vgcreate](https://linux.die.net/man/8/vgcreate)** (8), **[vgmerge](https://linux.die.net/man/8/vgmerge)** (8), **[vgremove](https://linux.die.net/man/8/vgremove)** (8), **[vgsplit](https://linux.die.net/man/8/vgsplit)** (8)