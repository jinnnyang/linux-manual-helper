---
title: vgimport(8) - Linux man page
source: "https://linux.die.net/man/8/vgimport"
---

# vgimport(8) - Linux man page

## Name

vgimport - make exported volume groups known to the system

## Synopsis

**vgimport** [ **-a** | **--all** ] [ **-d** | **--debug** ] [ **-h** | **-?** | **--help** ] [ **-v** | **--verbose** ] *VolumeGroupName* [ *VolumeGroupName* ...]

## Description

vgimport allows you to make a Volume Group that was previously exported using ***[vgexport](https://linux.die.net/man/8/vgexport)** (8)* known to the system again, perhaps after moving its Physical Volumes from a different machine.

## Options

See ***[lvm](https://linux.die.net/man/8/lvm)** (8)* for common options.

**-a** , **--all**
: Import all exported Volume Groups.

## See Also

***[lvm](https://linux.die.net/man/8/lvm)** (8)* , ***[pvscan](https://linux.die.net/man/8/pvscan)** (8)* , ***[vgexport](https://linux.die.net/man/8/vgexport)** (8)* , ***[vgscan](https://linux.die.net/man/8/vgscan)** (8)*