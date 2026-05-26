---
title: "mbk_vss(1): define ground power name pattern - Linux man page"
source: "https://linux.die.net/man/1/mbk_vss"
---

# mbk_vss(1) - Linux man page

## Name

MBK_VSS - define the ground power name pattern

## Synopsys

```
c-shell running
setenv MBK_VSS groundname
```

## Description

**MBK_VSS** sets the pattern to be matched in a name to indicate a ground node for the tools based upon Its default value is **vss** . Therefore all names of the form '* **vss** *' in indicates a ground node.

## Example

**setenv MBK_VSS gnd**

## See Also

**[mbk](https://linux.die.net/man/3/mbk)** (3), **[genlib](https://linux.die.net/man/1/genlib)** (1), **[isvss](https://linux.die.net/man/3/isvss)** (3), **[isvdd](https://linux.die.net/man/3/isvdd)** (3), **[mbk_vdd](https://linux.die.net/man/1/mbk_vdd)** (1).

## Referenced By

**[isck](https://linux.die.net/man/3/isck)** (3), **[ocp](https://linux.die.net/man/1/ocp)** (1)