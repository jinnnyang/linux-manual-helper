---
title: "pvremove(8): remove physical volume - Linux man page"
source: "https://linux.die.net/man/8/pvremove"
---

# pvremove(8) - Linux man page

## Name

pvremove - remove a physical volume

## Synopsis

**pvremove** [ **-d** | **--debug** ] [ **-h** | **--help** ] [ **-t** | **--test** ] [ **-v** | **--verbose** ] [ **--version** ] [ **-f** [ **f** ]| **--force** [ **--force** ]] [ **-y** | **--yes** ] *PhysicalVolume* [ *PhysicalVolume* ...]

## Description

pvremove wipes the label on a device so that LVM will no longer recognise it as a physical volume.

## Options

See ***[lvm](https://linux.die.net/man/8/lvm)** (8)* for common options.

**-ff** , **--force --force**
: Force the removal of a physical volume belonging to an existing volume group. Normally ***[vgreduce](https://linux.die.net/man/8/vgreduce)** (8)* should be used instead of this command. You cannot remove a physical volume which in use by some active logical volume.

**-y** , **--yes**
: Answer yes to all questions.

## See Also

***[lvm](https://linux.die.net/man/8/lvm)** (8)* , ***[pvcreate](https://linux.die.net/man/8/pvcreate)** (8)* , ***[pvdisplay](https://linux.die.net/man/8/pvdisplay)** (8)* , ***[vgreduce](https://linux.die.net/man/8/vgreduce)** (8)*