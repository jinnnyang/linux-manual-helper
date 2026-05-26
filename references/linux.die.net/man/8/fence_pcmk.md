---
title: fence_pcmk(8) - Linux man page
source: "https://linux.die.net/man/8/fence_pcmk"
---

# fence_pcmk(8) - Linux man page

## Name

fence_pcmk - Part of the Pacemaker cluster resource manager

## Synopsis

**fence_pcmk** [ *options* ]

## Description

Helper that presents a RHCS-style interface to stonith-ng for CMAN based clusters

Should never need to use invoked by the user directly

## Options

**-h**
: usage

**-n** <name>
: nodename

**-o** <string>
: Action: on | off | reset (default) | stat | hostlist

**-q**
: quiet mode

**-V**
: version