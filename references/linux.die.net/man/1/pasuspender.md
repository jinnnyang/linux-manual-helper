---
title: "pasuspender(1): Temporarily suspend PulseAudio - Linux man page"
source: "https://linux.die.net/man/1/pasuspender"
---

# pasuspender(1) - Linux man page

## Name

pasuspender - Temporarily suspend PulseAudio

## Synopsis

**pasuspender [ *options **] -- *PROGRAM **[ *ARGUMENTS ... **]***********

pasuspender --help

pasuspender --version

## Description

*pasuspender* is a tool that can be used to tell a local PulseAudio sound server to temporarily suspend access to the audio devices, to allow other applications access them directly. *pasuspender* will suspend access to the audio devices, fork a child process, and when the child process terminates, resume access again.

Make sure to include **--** in your *pasuspender* command line before passing the subprocess command line (as shown above). Otherwise *pasuspender* itself might end up interpreting the command line switches and options you intended to pass to the subprocess.

## Options

**-h | --help**
: Show help.

**--version**
: Show version information.

**-s | --server=** *SERVER*
: Specify the sound server to connect to.

## Authors

The PulseAudio Developers <mzchyfrnhqvb (at) 0pointer (dot) net>; PulseAudio is available from ***[http://pulseaudio.org/](http://pulseaudio.org/)***

## See Also

*****[pulseaudio](https://linux.die.net/man/1/pulseaudio)** (1)*** , *****[padsp](https://linux.die.net/man/1/padsp)** (1)*** , *****[pacmd](https://linux.die.net/man/1/pacmd)** (1)*** , *****[pactl](https://linux.die.net/man/1/pactl)** (1)***