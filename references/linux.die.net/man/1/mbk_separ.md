---
title: mbk_separ(1) - Linux man page
source: "https://linux.die.net/man/1/mbk_separ"
---

# mbk_separ(1) - Linux man page

## Name

MBK_SEPAR - define the separator character for hierarchy

## Synopsys

```
c-shell running
setenv MBK_SEPAR character
```

## Description

**MBK_SEPAR** sets the character that is to be used while concatening names, during a flatten, for example.

## Example

**setenv MBK_SEPAR /**

## See Also

**[mbk](https://linux.die.net/man/3/mbk)** (3), **[genlib](https://linux.die.net/man/1/genlib)** (1), **[concatname](https://linux.die.net/man/3/concatname)** (3), **[nameindex](https://linux.die.net/man/3/nameindex)** (3).

## Referenced By

**[flattenlofig](https://linux.die.net/man/3/flattenlofig)** (3), **[flattenphfig](https://linux.die.net/man/3/flattenphfig)** (3), **[rflattenlofig](https://linux.die.net/man/3/rflattenlofig)** (3), **[rflattenphfig](https://linux.die.net/man/3/rflattenphfig)** (3), **[spi](https://linux.die.net/man/5/spi)** (5)