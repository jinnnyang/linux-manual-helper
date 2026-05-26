---
title: "gtick(1): GTK+ metronome - Linux man page"
source: "https://linux.die.net/man/1/gtick"
---

# gtick(1) - Linux man page

## Name

gtick - A GTK+ metronome

## Synopsis

gtick

## Description

**GTick** is a metronome application written using the GTK+ widget set. Output is sent to the soundcard (using direct calls to /dev/dsp) providing a reliable timing guide.

**GTick** has a BPM (Beats Per Minute) scale of 30bpm to 250bpm, catering for almost any need; and it is known to work on Linux and FreeBSD with OSS interface. It includes a Volume control and different meters.

## Author

Alex Roberts <[bse@dial.pipex.com](mailto:bse@dial.pipex.com)>. DSP core rewrite, improvements and bugfixes by Roland Stigge <[stigge@antcom.de](mailto:stigge@antcom.de)> (current maintainer). This Manpage was initially written by Cord Beermann <[Cord@Wunder-Nett.org](mailto:Cord@wunder-nett.org)> for Debian.