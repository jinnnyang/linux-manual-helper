---
title: "vgmerge(8): merge two volume groups - Linux man page"
source: "https://linux.die.net/man/8/vgmerge"
---

# vgmerge(8) - Linux man page

## Name

vgmerge - merge two volume groups

## Synopsis

**vgmerge** [ **-A** | **--autobackup** { *y* | *n* }] [ **-d** | **--debug** ] [ **-h** | **-?** | **--help** ] [ **-l** | **--list** ] [ **-t** | **--test** ] [ **-v** | **--verbose** ] *DestinationVolumeGroupName SourceVolumeGroupName*

## Description

vgmerge merges two existing volume groups. The inactive *SourceVolumeGroupName* will be merged into the *DestinationVolumeGroupName* if physical extent sizes are equal and physical and logical volume summaries of both volume groups fit into *DestinationVolumeGroupName* 's limits.

## Options

See ***[lvm](https://linux.die.net/man/8/lvm)** (8)* for common options.

**-l** , **--list**
: Display merged *DestinationVolumeGroupName* like **vgdisplay -v** .

**-t** , **--test**
: Do a test run WITHOUT making any real changes.

## Examples

Merge the inactive volume group named "my_vg" into the active or inactive volume group named "databases" giving verbose runtime information:

**vgmerge -v databases my_vg**

## See Also

***[lvm](https://linux.die.net/man/8/lvm)** (8)* , ***[vgcreate](https://linux.die.net/man/8/vgcreate)** (8)* , ***[vgextend](https://linux.die.net/man/8/vgextend)** (8)* , ***[vgreduce](https://linux.die.net/man/8/vgreduce)** (8)*

## Referenced By

**[vgsplit](https://linux.die.net/man/8/vgsplit)** (8)