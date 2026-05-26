---
title: "projects(5): persistent project root defintion - Linux man page"
source: "https://linux.die.net/man/5/projects"
---

# projects(5) - Linux man page

## Name

projects - persistent project root defintion

## Description

The */etc/projects* file provides a mapping between numeric project identifiers and those directories which are the roots of the quota tree. Its format is simply:

```
# comments are hash-prefixed
# ...
10:/export/cage
42:/var/log
```

The */etc/projects* file is optional, instead **[xfs_quota](https://linux.die.net/man/8/xfs_quota)** (8) can be used with the **-p** argument to specify a project root directly for each operation.

## See Also

**[xfs_quota](https://linux.die.net/man/8/xfs_quota)** (8), **[xfsctl](https://linux.die.net/man/3/xfsctl)** (3), **[projid](https://linux.die.net/man/5/projid)** (5).