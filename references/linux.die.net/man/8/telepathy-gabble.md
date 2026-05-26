---
title: telepathy-gabble(8) - Linux man page
source: "https://linux.die.net/man/8/telepathy-gabble"
---

# telepathy-gabble(8) - Linux man page

## Name

telepathy-gabble - Telepathy connection manager for XMPP (Jabber)

## Synopsis

**/usr/libexec/telepathy-gabble**

## Description

Gabble implements the Telepathy D-Bus specification for XMPP (Jabber), allowing Telepathy clients like **empathy** (1) to connect to XMPP accounts, including Google Talk.

It is a D-Bus service which runs on the session bus, and should usually be started automatically by D-Bus activation. However, it might be useful to start it manually for debugging.

## Options

There are no command-line options.

## Environment

**GABBLE_LOGFILE** = *filename*

: If set, debug output will go to the given file rather than to stderr. If **+** is prepended to the *filename* (e.g. **GABBLE_LOGFILE=+gabble.log** ), debug output will be appended to the file; otherwise, any existing file will be replaced.

**GABBLE_DEBUG** = *type*
: May be set to "all" for full debug output, or various undocumented options (which may change from release to release) to filter the output. **LM_DEBUG** = *type* May be set to "all" for full debug output from the Loudmouth XMPP library used by Gabble, or various undocumented options (which may change from release to release) to filter the output. For general Gabble debugging, "net" is recommended.

## See Also

[http://telepathy.freedesktop.org/](http://telepathy.freedesktop.org/), [http://telepathy.freedesktop.org/wiki/CategoryGabble](http://telepathy.freedesktop.org/wiki/CategoryGabble), **empathy** (1)