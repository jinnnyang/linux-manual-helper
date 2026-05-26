---
title: dpm-modifyfs(1) - Linux man page
source: "https://linux.die.net/man/1/dpm-modifyfs"
---

# dpm-modifyfs(1) - Linux man page

## Name

dpm-modifyfs - modify the parameters of a disk pool filesystem

## Synopsis

**dpm-modifyfs --server** *fs_server* **--fs** *fs_name* [ **--st** *status* ] [ **--help** ]

## Description

**dpm-modifyfs** modifies the parameters of a disk pool filesystem.

This command requires ADMIN privilege.

## Options

*server*
: specifies the host name of the disk server where this filesystem is mounted.

*fs*
: specifies the mount point of the dedicated filesystem.

*status*
: New status of this filesystem. It can be set to 0 (enabled read/write) or **DISABLED** or **RDONLY** . This can be either alphanumeric or the corresponding numeric value.

## Example

```
dpm-modifyfs --server sehost --fs /data --st RDONLY
```

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****dpm** (1)*** , *****[dpm_modifyfs](https://linux.die.net/man/3/dpm_modifyfs)** (3)***