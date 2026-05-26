---
title: "mountpoint(1): see if directory is mountpoint - Linux man page"
source: "https://linux.die.net/man/1/mountpoint"
---

# mountpoint(1) - Linux man page

## Name

mountpoint - see if a directory is a mountpoint

## Synopsis

**/bin/mountpoint** [ **-q** ] [ **-d** ] */path/to/directory*  
**/bin/mountpoint** -x */dev/device*

## Description

**Mountpoint** checks if the directory is a mountpoint.

## Options

**-q**
: Be quiet - don't print anything.

**-d**
: Print major/minor device number of the filesystem on stdout.

**-x**
: Print major/minor device number of the blockdevice on stdout.

## Exit Status

Zero if the directory is a mountpoint, non-zero if not.

## Notes

Symbolic links are not followed, except when the **-x** option is used. To force following symlinks, add a trailing slash to the path of the directory.

The name of the command is misleading when the -x option is used, but the option is useful for comparing if a directory and a device match up, and there is no other command that can print the info easily.

## Author

Miquel van Smoorenburg, [miquels@cistron.nl](mailto:miquels@cistron.nl)

## See Also

***[stat](https://linux.die.net/man/1/stat)** (1)*