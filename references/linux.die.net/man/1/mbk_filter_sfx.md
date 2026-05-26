---
title: mbk_filter_sfx(1) - Linux man page
source: "https://linux.die.net/man/1/mbk_filter_sfx"
---

# mbk_filter_sfx(1) - Linux man page

## Name

MBK_FILTER_SFX - define the inputoutput filter suffixe.

## Description

**MBK_FILTER_SFX** tells to Alliance the extention set by compression tools. This variable must be set in order to activate filters. Note the leading points of extention must be set if necessary.

## Example

```
For compressed files with gzip :
```

**setenv MBK_FILTER_SFX ".gz"**

## See Also

**[mbk](https://linux.die.net/man/3/mbk)** (3), **[mbk_in_filter](https://linux.die.net/man/1/mbk_in_filter)** (1), **[mbk_out_filter](https://linux.die.net/man/1/mbk_out_filter)** (1), **[mbkenv](https://linux.die.net/man/3/mbkenv)** (3).