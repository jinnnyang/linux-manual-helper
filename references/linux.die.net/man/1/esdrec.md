---
title: "esdrec(1): record sound file - Linux man page"
source: "https://linux.die.net/man/1/esdrec"
---

# esdrec(1) - Linux man page

## Name

esdrec - record a sound file

## Synopsis

**esdrec** [- **s** *hostname* : *port* ] [- **b** ] [- **h** ] [- **m** ] [- **r** *freq* ]

## Description

The **esdrec** application pipes data from the sound device to **stdout** using the Enlightened Sound Daemon ( **esd** ).

## Options

The following options are supported:

**-s** *hostname* : *port*

Contact the **esd** server on *hostname* at *port* .

**-b**

Specify that the output should be in 8-bit format. By default, the output is in 16-bit format.

**-h**

Display help text, and exit.

**-m**

Specify that the output should be in mono format. By default, the output is in stereo format.

**-r** *freq*

Specify that the output rate should be set to *freq* . By default, the output rate is set to 44.1 kHz.

## Examples

**Example 1: Record sound from sound device to file "sample"**

```
example%  esdrec > sample
```

## Exit Status

The following exit values are returned:

**0**

: Application exited successfully

**>0**
: Application exited with failure

## See Also

**[esd](https://linux.die.net/man/1/esd)** (1), **[esdcat](https://linux.die.net/man/1/esdcat)** (1), **[esddsp](https://linux.die.net/man/1/esddsp)** (1), **[esdloop](https://linux.die.net/man/1/esdloop)** (1), **[esdplay](https://linux.die.net/man/1/esdplay)** (1), **[esdsample](https://linux.die.net/man/1/esdsample)** (1), **[esd-config](https://linux.die.net/man/1/esd-config)** (1), **[esdctl](https://linux.die.net/man/1/esdctl)** (1), **[esdfilt](https://linux.die.net/man/1/esdfilt)** (1), **[esdmon](https://linux.die.net/man/1/esdmon)** (1)