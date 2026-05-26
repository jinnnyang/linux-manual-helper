---
title: "esdfilt(1): Enlightened Sound Daemon - Linux man page"
source: "https://linux.die.net/man/1/esdfilt"
---

# esdfilt(1) - Linux man page

## Name

esdfilt - The Enlightened Sound Daemon

## Description

EsounD filter. Sample esd filter program that implements halving and doubling, Optionally writing the new data to a seperate file.

## Usage

esdfilt [ OPTIONS ] [ FILE ]

"-s", --server=HOSTNAME set EsounD server "-b", output file should be 8-bit "-m", output file should be mono "-r" RATE , set output rate to RATE "-half" halve each sample "-double" double each sample

If FILE is specified, the filtered output will be written there. Otherwise it will be written back to esound to change the output to the sound device.

## See Also

**[esd](https://linux.die.net/man/1/esd)** (1), **[esdcat](https://linux.die.net/man/1/esdcat)** (1), **[esddsp](https://linux.die.net/man/1/esddsp)** (1), **[esdloop](https://linux.die.net/man/1/esdloop)** (1), **[esdplay](https://linux.die.net/man/1/esdplay)** (1), **[esdsample](https://linux.die.net/man/1/esdsample)** (1), **[esd-config](https://linux.die.net/man/1/esd-config)** (1), **[esdctl](https://linux.die.net/man/1/esdctl)** (1), **[esdmon](https://linux.die.net/man/1/esdmon)** (1), **[esdrec](https://linux.die.net/man/1/esdrec)** (1)