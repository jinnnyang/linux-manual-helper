---
title: fbdevhw(4) - Linux man page
source: "https://linux.die.net/man/4/fbdevhw"
---

# fbdevhw(4) - Linux man page

## Name

fbdevhw - os-specific submodule for framebuffer device access

## Description

**fbdevhw** provides functions for talking to a framebuffer device. It is os-specific. It is a submodule used by other video drivers. A **fbdevhw** module is currently available for linux framebuffer devices.

***[fbdev](https://linux.die.net/man/4/fbdev)** (4)* is a non-accelerated driver which runs on top of the fbdevhw module. fbdevhw can be used by other drivers too, this is usually activated with 'Option "UseFBDev"' in the device section.

## See Also

***[xorg](https://linux.die.net/man/1/xorg)** (1)* , ***[xorg.conf](https://linux.die.net/man/5/xorg.conf)** (5)* , ***xorgconfig** (1)* , ***[xserver](https://linux.die.net/man/1/xserver)** (1)* , ***[x](https://linux.die.net/man/7/x)** (7)* , ***[fbdev](https://linux.die.net/man/4/fbdev)** (4)*

## Authors

Authors include: Gerd Knorr, based on the XF68_FBDev Server code (Martin Schaller, Geert Uytterhoeven).

## Referenced By

**[glint](https://linux.die.net/man/4/glint)** (4), **[mga](https://linux.die.net/man/4/mga)** (4), **[nv](https://linux.die.net/man/4/nv)** (4), **[r128](https://linux.die.net/man/4/r128)** (4)