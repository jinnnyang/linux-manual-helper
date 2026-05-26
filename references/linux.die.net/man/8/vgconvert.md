---
title: vgconvert(8) - Linux man page
source: "https://linux.die.net/man/8/vgconvert"
---

# vgconvert(8) - Linux man page

## Name

vgconvert - convert volume group metadata format

## Synopsis

**vgconvert** [ **-d** | **--debug** ] [ **-h** | **--help** ] [ **-t** | **--test** ] [ **-v** | **--verbose** ] [ **--labelsector** ] [ **-M** | **--metadatatype** *type* ] [ **--pvmetadatacopies** *NumberOfCopies* ] [ **--metadatasize** *size* ] [ **--version** ] *VolumeGroupName* [ *VolumeGroupName* ...]

## Description

vgconvert converts *VolumeGroupName* metadata from one format to another provided that the metadata fits into the same space.

## Options

See ***[lvm](https://linux.die.net/man/8/lvm)** (8)* and ***[pvcreate](https://linux.die.net/man/8/pvcreate)** (8)* for options.

## Examples

Convert volume group vg1 from LVM1 metadata format to the new LVM2 metadata format.

**vgconvert -M2 vg1**

## Recovery

Use ***[pvscan](https://linux.die.net/man/8/pvscan)** (8)* to see which PVs lost their metadata. Run ***[pvcreate](https://linux.die.net/man/8/pvcreate)** (8)* with the **--uuid** and **--restorefile** options on each such PV to reformat it as it was, using the archive file that ***vgconvert** (8)* created at the start of the procedure. Finally run ***[vgcfgrestore](https://linux.die.net/man/8/vgcfgrestore)** (8)* with that archive file to restore the original metadata.

## See Also

***[lvm](https://linux.die.net/man/8/lvm)** (8)* , ***[pvcreate](https://linux.die.net/man/8/pvcreate)** (8)* , ***[vgcfgrestore](https://linux.die.net/man/8/vgcfgrestore)** (8)*

## Referenced By

**[pvmove](https://linux.die.net/man/8/pvmove)** (8)