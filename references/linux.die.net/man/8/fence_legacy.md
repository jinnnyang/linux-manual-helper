---
title: fence_legacy(8) - Linux man page
source: "https://linux.die.net/man/8/fence_legacy"
---

# fence_legacy(8) - Linux man page

## Name

fence_legacy - Part of the Pacemaker cluster resource manager

## Synopsis

**fence_legacy** [ *options* ]

## Description

Helper that presents a RHCS-style interface for Linux-HA stonith plugins

Should never need to use invoked by the user directly

## Options

**-h**
: usage

**-t** <sub agent>
: sub agent

**-n** <name>
: nodename

**-o** <string>
: Action: on | off | reset (default) | stat | hostlist

**-s** <stonith>
: stonith command

**-q**
: quiet mode

**-V**
: version