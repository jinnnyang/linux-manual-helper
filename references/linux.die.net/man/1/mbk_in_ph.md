---
title: mbk_in_ph(1) - Linux man page
source: "https://linux.die.net/man/1/mbk_in_ph"
---

# mbk_in_ph(1) - Linux man page

## Name

MBK_IN_PH - define the physical input format of mbk and genlib

## Synopsys

```
c-shell running
setenv MBK_IN_PH format
```

## Description

**MBK_IN_PH** sets the physical input format of the mbk data structure. The data structure will be filled with informations found in the given format file.

valid formats are :
: - **ap** , alliance physical format  
  - **cp** , vti physical format

## Errors

**"MBK_IN_PH : 'xxx' unknown format"**

: The argument given to the setenv is not a legal physical input format for mbk. You must changed it before any other action.

## Example

**setenv MBK_IN_PH al**

## See Also

**[mbk](https://linux.die.net/man/3/mbk)** (3), **[genlib](https://linux.die.net/man/1/genlib)** (1), **[mbk_out_ph](https://linux.die.net/man/1/mbk_out_ph)** (1).

## Referenced By

**[cougar](https://linux.die.net/man/1/cougar)** (1), **[genlib_place](https://linux.die.net/man/3/genlib_place)** (3), **[genlib_place_bottom](https://linux.die.net/man/3/genlib_place_bottom)** (3), **[genlib_place_left](https://linux.die.net/man/3/genlib_place_left)** (3), **[genlib_place_on](https://linux.die.net/man/3/genlib_place_on)** (3), **[genlib_place_right](https://linux.die.net/man/3/genlib_place_right)** (3), **[genlib_place_top](https://linux.die.net/man/3/genlib_place_top)** (3), **[graal](https://linux.die.net/man/1/graal)** (1), **[loadphfig](https://linux.die.net/man/3/loadphfig)** (3), **[mbkenv](https://linux.die.net/man/3/mbkenv)** (3), **[nero](https://linux.die.net/man/1/nero)** (1), **[ocp](https://linux.die.net/man/1/ocp)** (1), **[ring](https://linux.die.net/man/1/ring)** (1), **[s2r](https://linux.die.net/man/1/s2r)** (1)