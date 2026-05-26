---
title: "esdmon(1): Enlightened Sound Daemon - Linux man page"
source: "https://linux.die.net/man/1/esdmon"
---

# esdmon(1) - Linux man page

## Name

esdmon - The Enlightened Sound Daemon

## Description

EsounD monitor. Opens the esd socket and duplicates the stream being sent to the sound device.

## Usage

esdmon [ OPTIONS ] [ FILE ]

Options:

"-s", --server=HOSTNAME set EsounD server "-b", output file should be 8-bit "-m", output file should be mono "-r" RATE , set output rate to RATE

FILE is the file to write the output stream to. Default is stdout.

## See Also

**[esd](https://linux.die.net/man/1/esd)** (1), **[esdcat](https://linux.die.net/man/1/esdcat)** (1), **[esddsp](https://linux.die.net/man/1/esddsp)** (1), **[esdloop](https://linux.die.net/man/1/esdloop)** (1), **[esdplay](https://linux.die.net/man/1/esdplay)** (1), **[esdsample](https://linux.die.net/man/1/esdsample)** (1), **[esd-config](https://linux.die.net/man/1/esd-config)** (1), **[esdctl](https://linux.die.net/man/1/esdctl)** (1), **[esdfilt](https://linux.die.net/man/1/esdfilt)** (1), **[esdrec](https://linux.die.net/man/1/esdrec)** (1)