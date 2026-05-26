---
title: "dpm-addfs(1): add filesystem to disk pool - Linux man page"
source: "https://linux.die.net/man/1/dpm-addfs"
---

# dpm-addfs(1) - Linux man page

## Name

dpm-addfs - add a filesystem to a disk pool

## Synopsis

**dpm-addfs --poolname** *pool_name* **--server** *fs_server* **--fs** *fs_name* [ **--st** *status* ] [ **--help** ]

## Description

**dpm-addfs** adds a filesystem to a disk pool.

This command requires ADMIN privilege.

## Options

*pool_name*
: specifies the disk pool name previously defined using **dpm-addpool** .

*server*
: specifies the host name of the disk server where this filesystem is mounted.

*fs*
: specifies the mount point of the dedicated filesystem.

*status*
: Initial status of this filesystem. It can be set to 0 or **DISABLED** or **RDONLY** .

## Example

```
dpm-addfs --poolname Volatile --server sehost --fs /data
```

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****dpm** (1)*** , *****[dpm_addfs](https://linux.die.net/man/3/dpm_addfs)** (3)*** , *****[dpm-addpool](https://linux.die.net/man/1/dpm-addpool)** (1)***

## Referenced By

**[dpm-qryconf](https://linux.die.net/man/1/dpm-qryconf)** (1)