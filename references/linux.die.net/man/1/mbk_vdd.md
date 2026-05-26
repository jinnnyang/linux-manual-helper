---
title: mbk_vdd(1) - Linux man page
source: "https://linux.die.net/man/1/mbk_vdd"
---

# mbk_vdd(1) - Linux man page

## Name

MBK_VDD - define the high level power name pattern

## Synopsys

```
c-shell running
setenv MBK_VDD powername
```

## Description

**MBK_VDD** sets the pattern to be matched in a name to indicate a power supply for the tools based upon **mbk** . Its default value is **vdd** . Therefore all names of the form '* **vdd** *' indicates a power supply.

## Example

**setenv MBK_VDD vcc**

## See Also

**[mbk](https://linux.die.net/man/3/mbk)** (3), **[genlib](https://linux.die.net/man/1/genlib)** (1), **[isvdd](https://linux.die.net/man/3/isvdd)** (3), **[isvss](https://linux.die.net/man/3/isvss)** (3), **[mbk_vss](https://linux.die.net/man/1/mbk_vss)** (1).

## Referenced By

**[isck](https://linux.die.net/man/3/isck)** (3), **[mbk_ck](https://linux.die.net/man/1/mbk_ck)** (1), **[ocp](https://linux.die.net/man/1/ocp)** (1)