---
title: "esdcompat(1): PulseAudio ESD wrapper script - Linux man page"
source: "https://linux.die.net/man/1/esdcompat"
---

# esdcompat(1) - Linux man page

## Name

esdcompat - PulseAudio ESD wrapper script

## Synopsis

**esdcompat [ *options **]*****

esdcompat --help

esdcompat --version

## Description

*esdcompat* is a compatiblity script that takes the same arguments as the ESD sound daemon *****[esd](https://linux.die.net/man/1/esd)** (1)*** , but uses them to start a the PulseAudio sound server with the appropriate parameters. It is required to make PulseAudio a drop-in replacement for esd, i.e. it can be used to make *****[gnome-session](https://linux.die.net/man/1/gnome-session)** (1)*** start up PulseAudio instead of esd.

It is recommended to make *esd* a symbolic link to this script.

## Options

**-h | --help**
: Show help.

**--version**
: Show version information.

**-tcp | -promiscuous | -d | -b | -r | -as | -unix | -public | -terminate | -nobeeps | -trust | -port | -bind**
: These options understood by the original *esd* are ignored by *esdcompat* .

**-spawnpid | -spawnfd**
: These internally used options understood by the original *esd* are properly handled by *esdcompat* , however are not to be used manually.

## Authors

The PulseAudio Developers <mzchyfrnhqvb (at) 0pointer (dot) net>; PulseAudio is available from ***[http://pulseaudio.org/](http://pulseaudio.org/)***

## See Also

*****[pulseaudio](https://linux.die.net/man/1/pulseaudio)** (1)*** , *****[esd](https://linux.die.net/man/1/esd)** (1)***