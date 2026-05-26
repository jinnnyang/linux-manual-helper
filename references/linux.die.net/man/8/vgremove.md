---
title: "vgremove(8): remove volume group - Linux man page"
source: "https://linux.die.net/man/8/vgremove"
---

# vgremove(8) - Linux man page

## Name

vgremove - remove a volume group

## Synopsis

**vgremove** [ **-d** | **--debug** ] [ **-f** | **--force** ] [ **-h** | **-?** | **--help** ] [ **--noudevsync** ] [ **-t** | **--test** ] [ **-v** | **--verbose** ] *VolumeGroupName* [ *VolumeGroupName* ...]

## Description

vgremove allows you to remove one or more volume groups. If one or more physical volumes in the volume group are lost, consider **vgreduce --removemissing** to make the volume group metadata consistent again.

If there are logical volumes that exist in the volume group, a prompt will be given to confirm removal. You can override the prompt with **-f** .

## Options

See ***[lvm](https://linux.die.net/man/8/lvm)** (8)* for common options.

**-f** , **--force**
: Force the removal of any logical volumes on the volume group without confirmation.

**--noudevsync**
: Disable udev synchronisation. The process will not wait for notification from udev. It will continue irrespective of any possible udev processing in the background. You should only use this if udev is not running or has rules that ignore the devices LVM2 creates.

## See Also

***[lvm](https://linux.die.net/man/8/lvm)** (8)* , ***[lvremove](https://linux.die.net/man/8/lvremove)** (8)* , ***[vgcreate](https://linux.die.net/man/8/vgcreate)** (8)* , ***[vgreduce](https://linux.die.net/man/8/vgreduce)** (8)*