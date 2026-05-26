---
title: "projid(5): project name mapping file - Linux man page"
source: "https://linux.die.net/man/5/projid"
---

# projid(5) - Linux man page

## Name

projid - the project name mapping file

## Description

The */etc/projid* file provides a mapping between numeric project identifiers and a simple human readable name (similar relationship to the one that exists between usernames and uids). Its format is simply:

```
# comments are hash-prefixed
# ...
cage:10
logfiles:42
```

This file is optional, if a project identifier cannot be mapped to a name, it will be parsed and displayed as a numeric value.

## See Also

**[xfs_quota](https://linux.die.net/man/8/xfs_quota)** (8), **[xfsctl](https://linux.die.net/man/3/xfsctl)** (3), **[projects](https://linux.die.net/man/5/projects)** (5).