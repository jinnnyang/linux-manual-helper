---
title: esddsp(1) - Linux man page
source: "https://linux.die.net/man/1/esddsp"
---

# esddsp(1) - Linux man page

## Name

esddsp - attempt to reroute audio device to esd

## Description

esddsp can allow non-esd applications to be routed through esd.

## Usage

esddsp [options] player arguments

options:

```
-h, --help                show brief help
-s, --server=HOST:PORT    contact esd server on host at port
-m, --mixer               enable mixer support
-n, --name=NAME           use name to identify player to esd
-v, --verbose             show parameters
--mmap                    use memory mapping emulation
                            (useful for games like quake)
```

## See Also

**[esd](https://linux.die.net/man/1/esd)** (1), **[esdcat](https://linux.die.net/man/1/esdcat)** (1), **[esdloop](https://linux.die.net/man/1/esdloop)** (1), **[esdplay](https://linux.die.net/man/1/esdplay)** (1), **[esdsample](https://linux.die.net/man/1/esdsample)** (1), **[esd-config](https://linux.die.net/man/1/esd-config)** (1), **[esdctl](https://linux.die.net/man/1/esdctl)** (1), **[esdfilt](https://linux.die.net/man/1/esdfilt)** (1), **[esdmon](https://linux.die.net/man/1/esdmon)** (1), **[esdrec](https://linux.die.net/man/1/esdrec)** (1)