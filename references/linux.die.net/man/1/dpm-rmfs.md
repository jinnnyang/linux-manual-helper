---
title: dpm-rmfs(1) - Linux man page
source: "https://linux.die.net/man/1/dpm-rmfs"
---

# dpm-rmfs(1) - Linux man page

## Name

dpm-rmfs - remove a filesystem from a disk pool definition

## Synopsis

**dpm-rmfs --server** *fs_server* **--fs** *fs_name* [ **--help** ]

## Description

**dpm-rmfs** removes a filesystem from a disk pool definition.

This command requires ADMIN privilege.

## Options

*server*
: specifies the host name of the disk server where this filesystem is mounted.

*fs*
: specifies the mount point of the dedicated filesystem.

## Example

```
dpm-rmfs --server sehost --fs /data
```

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****dpm** (1)*** , *****[dpm_rmfs](https://linux.die.net/man/3/dpm_rmfs)** (3)***