---
title: "shinken-receiver(8): Shinken receiver daemon - Linux man page"
source: "https://linux.die.net/man/8/shinken-receiver"
---

# shinken-receiver(8) - Linux man page

## Name

shinken-receiver - Shinken receiver daemon

## Synopsis

shinken-receiver [I]options]] ...

## Description

Shinken receiver daemon

The shinken-receiver daemon manages passive information and serves as a buffer that will be read from by the shinken-arbiter to dispatch data.

## Options

**--version**
: Show version number and exit

**-c I]CONFIGFILE], --config I]CONFIGFILE]**
: Config file

**-d, --daemon**
: Run in daemon mode.

**-r, --replace**
: Replace previous running arbiter.

**-h, --help**
: Print detailed help screen.

**--debugfile I]FILE]**
: Enable debug logging to I]FILE]

## Authors

David Hannequin. Arthur Gautier. Michael Leinartas.