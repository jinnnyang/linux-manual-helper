---
title: "mbk_ck(1): define clock name pattern - Linux man page"
source: "https://linux.die.net/man/1/mbk_ck"
---

# mbk_ck(1) - Linux man page

## Name

MBK_CK - define the clock name pattern

## Synopsys

```
c-shell running
setenv MBK_CK cke
```

## Description

**MBK_CK** sets the pattern to be matched in a name to indicate a clock for the tools based upon **mbk** . Its default value is **ck** . Therefore all names of the form '* **ck** *' indicates a clock.

## Example

**setenv MBK_CK vcc**

## See Also

**[mbk](https://linux.die.net/man/3/mbk)** (3), **[genlib](https://linux.die.net/man/1/genlib)** (1), **[isvdd](https://linux.die.net/man/3/isvdd)** (3), **[isvss](https://linux.die.net/man/3/isvss)** (3), ****[isck](https://linux.die.net/man/3/isck)** (3), MBK_VSS** (1), **[mbk_vdd](https://linux.die.net/man/1/mbk_vdd)** (1).