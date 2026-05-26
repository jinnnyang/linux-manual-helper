---
title: "xmbind(1): Configures virtual key bindings - Linux man page"
source: "https://linux.die.net/man/1/xmbind"
---

# xmbind(1) - Linux man page

## Name

**xmbind** - Configures virtual key bindings

## Synopsis

**xmbind** [ *options* ] [ *file* ]

## Description

**xmbind** is an X Window System client that configures the virtual key bindings for Motif applications. This action is performed by **mwm** at its startup, so the **xmbind** client is only needed when **mwm** is not in use, or when you want to change bindings without restarting **mwm** . If a file is specified, its contents are used as the virtual key bindings. If a file is not specified, the file **.motifbind** in the user's home directory is used. If this file is not found, **xmbind** loads the default virtual key bindings, as described in **[virtualbindings](https://linux.die.net/man/3/virtualbindings)** (3).

**Options**

**-display**

This option specifies the display to use; see **X** (1).

## Related

**[virtualbindings](https://linux.die.net/man/3/virtualbindings)** (3) and **X** (1).

## Referenced By

**[lesstif](https://linux.die.net/man/1/lesstif)** (1), **[virtualbindings](https://linux.die.net/man/5/virtualbindings)** (5)