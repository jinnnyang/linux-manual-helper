---
title: "padsp(1): PulseAudio OSS Wrapper - Linux man page"
source: "https://linux.die.net/man/1/padsp"
---

# padsp(1) - Linux man page

## Name

padsp - PulseAudio OSS Wrapper

## Synopsis

**padsp [ *options **] *PROGRAM **[ *ARGUMENTS ... **]***********

padsp -h

## Description

*padsp* starts the specified program and redirects its access to OSS compatible audio devices ( */dev/dsp* and auxiliary devices) to a PulseAudio sound server.

*padsp* uses the $LD_PRELOAD environment variable that is interpreted by *****[ld.so](https://linux.die.net/man/8/ld.so)** (8)*** and thus does not work for SUID binaries and statically built executables.

Equivalent to using *padsp* is starting an application with $LD_PRELOAD set to *libpulsedsp.so*

## Options

**-h | --help**
: Show help.

**-s** *SERVER*
: Set the PulseAudio server to connect to.

**-n** *NAME*
: The client application name that shall be passed to the server when connecting.

**-m** *NAME*
: The stream name that shall be passed to the server when creating a stream.

**-M**
: Disable */dev/mixer* emulation.

**-S**
: Disable */dev/sndstat* emulation.

**-D**
: Disable */dev/dsp* emulation.

**-d**
: Enable debug output.

## Authors

The PulseAudio Developers <mzchyfrnhqvb (at) 0pointer (dot) net>; PulseAudio is available from ***[http://pulseaudio.org/](http://pulseaudio.org/)***

## See Also

*****[pulseaudio](https://linux.die.net/man/1/pulseaudio)** (1)*** , *****[pasuspender](https://linux.die.net/man/1/pasuspender)** (1)*** , *****[ld.so](https://linux.die.net/man/8/ld.so)** (8)***