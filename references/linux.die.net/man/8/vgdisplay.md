---
title: "vgdisplay(8): attribs of volume groups - Linux man page"
source: "https://linux.die.net/man/8/vgdisplay"
---

# vgdisplay(8) - Linux man page

## Name

vgdisplay - display attributes of volume groups

## Synopsis

**vgdisplay** [ **-A** | **--activevolumegroups** ] [ **-c** | **--colon** ] [ **-s** | **--short** ] [ **-v** | **--verbose** ] [ **-d** | **--debug** ] [ **-h** | **--help** ] [ **--ignorelockingfailure** ] [ **--nosuffix** ] [ **-P** | **--partial** ] [ **--units** *hHbBsSkKmMgGtTpPeE* ] [ **--version** ] [ *VolumeGroupName* [ *VolumeGroupName* ...]]

**vgdisplay --columns** | **-C** [ **--aligned** ] [ **-d** | **--debug** ] [ **-h** | **-?** | **--help** ] [ **--ignorelockingfailure** ] [ **--noheadings** ] [ **--nosuffix** ] [ **-o|--options** [ *+* ] *Field1* [ *,Field2* ...]] [ **-O** | **--sort** [ *+* | *-* ] *Key1* [ *,* [ *+* | *-* ] *Key2* ...]] [ **-P** | **--partial** ] [ **--separator** *Separator* ] [ **--unbuffered** ] [ **--units** *hHbBsSkKmMgGtTpPeE* ] [ **-v** | **--verbose** ] [ **--version** ] [ *VolumeGroupName* [ *VolumeGroupName* ...]]

## Description

vgdisplay allows you to see the attributes of *VolumeGroupName* (or all volume groups if none is given) with it's physical and logical volumes and their sizes etc.

***[vgs](https://linux.die.net/man/8/vgs)** (8)* is an alternative that provides the same information in the style of ***[ps](https://linux.die.net/man/1/ps)** (1)* .

## Options

See ***[lvm](https://linux.die.net/man/8/lvm)** (8)* for common options and ***[vgs](https://linux.die.net/man/8/vgs)** (8)* for options given with **--columns** .

**-A** , **--activevolumegroups**
: Only select the active volume groups.

**-c** , **--colon**
: 
  Generate colon separated output for easier parsing in scripts or programs. N.B. ***[vgs](https://linux.die.net/man/8/vgs)** (8)* provides considerably more control over the output.
  
  ```
  The values are:
  1  volume group name
  2  volume group access
  3  volume group status
  4  internal volume group number
  5  maximum number of logical volumes
  6  current number of logical volumes
  7  open count of all logical volumes in this volume group
  8  maximum logical volume size
  9  maximum number of physical volumes
  10 current number of physical volumes
  11 actual number of physical volumes
  12 size of volume group in kilobytes
  13 physical extent size
  14 total number of physical extents for this volume group
  15 allocated number of physical extents for this volume group
  16 free number of physical extents for this volume group
  17 uuid of volume group
  ```

**-s** , **--short**
: Give a short listing showing the existence of volume groups.

**-v** , **--verbose**
: Display verbose information containing long listings of physical and logical volumes. If given twice, also display verbose runtime information of vgdisplay's activities.

**--version**
: Display version and exit successfully.

**--columns** | **-C**
: Display output in columns, the equivalent of ***[vgs](https://linux.die.net/man/8/vgs)** (8)* . Options listed are the same as options given in ***[vgs](https://linux.die.net/man/8/vgs)** (8)* .

## See Also

***[lvm](https://linux.die.net/man/8/lvm)** (8)* , ***[vgs](https://linux.die.net/man/8/vgs)** (8)* , ***[pvcreate](https://linux.die.net/man/8/pvcreate)** (8)* , ***[vgcreate](https://linux.die.net/man/8/vgcreate)** (8)* , ***[lvcreate](https://linux.die.net/man/8/lvcreate)** (8)*