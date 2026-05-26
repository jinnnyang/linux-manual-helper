---
title: mkromdic(1) - Linux man page
source: "https://linux.die.net/man/1/mkromdic"
---

# mkromdic(1) - Linux man page

## Name

mkromdic - To compile romaji-kana conversion table

## Synopsys

**mkromdic [** *options* **…]** *file*

## Description

*mkromdic* compiles a text file *file* , which defines the translation rule between romaji and kana. In addition to the following *options* , it is possible to pass **[cpp](https://linux.die.net/man/1/cpp)** (1) options.

## Options

-m

Add ''SOKUON'' rules to the obsolete format table which were used in Canna 1.2.

## Examples

```
mkromdic romaji.kpdef

romaji.kp is created.
```

## See Also

**[cpp](https://linux.die.net/man/1/cpp)** (1), **[dpromdic](https://linux.die.net/man/1/dpromdic)** (1)

## Referenced By

**[rkcloseroma](https://linux.die.net/man/3/rkcloseroma)** (3), **[rkopenroma](https://linux.die.net/man/3/rkopenroma)** (3)