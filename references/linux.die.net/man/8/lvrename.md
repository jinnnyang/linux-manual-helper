---
title: "lvrename(8): rename logical volume - Linux man page"
source: "https://linux.die.net/man/8/lvrename"
---

# lvrename(8) - Linux man page

## Name

lvrename - rename a logical volume

## Synopsis

**lvrename** [ **-A** | **--autobackup** { *y* | *n* }] [ **-d** | **--debug** ] [ **-h** | **--help** ] [ **-t** | **--test** ] [ **-v** | **--verbose** ] [ **--version** ] [ **-f** | **--force** ] [ **--noudevsync** ] { *OldLogicalVolume* { *Name* | *Path* } *NewLogicalVolume* { *Name* | *Path* } | *VolumeGroupName* OldLogicalVolumeName NewLogicalVolumeName}

## Description

lvrename renames an existing logical volume from *OldLogicalVolume* { *Name* | *Path* } to *NewLogicalVolume* { *Name* | *Path* }.

## Options

See ***[lvm](https://linux.die.net/man/8/lvm)** (8)* for common options.

**--noudevsync**
: Disable udev synchronisation. The process will not wait for notification from udev. It will continue irrespective of any possible udev processing in the background. You should only use this if udev is not running or has rules that ignore the devices LVM2 creates.

## Example

To rename lvold in volume group vg02 to lvnew:

**lvrename /dev/vg02/lvold vg02/lvnew**

An alternate syntax to rename this logical volume is:

**lvrename vg02 lvold lvnew**

## See Also

***[lvm](https://linux.die.net/man/8/lvm)** (8)* , ***[lvchange](https://linux.die.net/man/8/lvchange)** (8)* , ***[vgcreate](https://linux.die.net/man/8/vgcreate)** (8)* , ***[vgrename](https://linux.die.net/man/8/vgrename)** (8)*

## Referenced By

**[lvconvert](https://linux.die.net/man/8/lvconvert)** (8), **[lvcreate](https://linux.die.net/man/8/lvcreate)** (8)