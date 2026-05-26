---
title: vpbruteforcerender(3) - Linux man page
source: "https://linux.die.net/man/3/vpbruteforcerender"
---

# vpbruteforcerender(3) - Linux man page

## Name

vpBruteForceRender - render using a simple brute-force method

## Synopsis

#include <volpack.h>

vpResult

**vpBruteForceRender(** *vpc* **)**
: vpContext * *vpc;*

## Arguments

*vpc*

VolPack context from **vpCreateContext.**

## Description

This function is for debugging purposes only. It performs the same function as **vpRenderRawVolume** , but uses a simpler, very inefficient algorithm. The two functions should produce identical results.

## See Also

**[volpack](https://linux.die.net/man/3/volpack)** (3), **[vprenderrawvolume](https://linux.die.net/man/3/vprenderrawvolume)** (3)