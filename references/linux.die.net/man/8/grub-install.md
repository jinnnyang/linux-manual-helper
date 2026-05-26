---
title: "grub-install(8): install GRUB on your drive - Linux man page"
source: "https://linux.die.net/man/8/grub-install"
---

# grub-install(8) - Linux man page

## Name

grub-install - install GRUB on your drive

## Synopsis

**grub-install** [ *OPTION* ] *install_device*

## Description

Install GRUB on your drive.

**-h** , **--help**
: print this message and exit

**-v** , **--version**
: print the version information and exit

**--root-directory** = *DIR*
: install GRUB images under the directory DIR instead of the root directory

**--grub-shell** = *FILE*
: use FILE as the grub shell

**--no-floppy**
: do not probe any floppy drive

**--force-lba**
: force GRUB to use LBA mode even for a buggy BIOS

**--recheck**
: 
  probe a device map even if it already exists
  
  This option is unreliable and its use is strongly discouraged.

INSTALL_DEVICE can be a GRUB device name or a system device filename.

grub-install copies GRUB images into the DIR/boot directory specfied by **--root-directory** , and uses the grub shell to install grub into the boot sector.

## Reporting Bugs

Report bugs to <[bug-grub@gnu.org](mailto:bug-grub@gnu.org)>.

## See Also

The full documentation for **grub-install** is maintained as a Texinfo manual. If the **info** and **grub-install** programs are properly installed at your site, the command

**info grub-install**

should give you access to the complete manual.

## Referenced By

**[virt-resize](https://linux.die.net/man/1/virt-resize)** (1)