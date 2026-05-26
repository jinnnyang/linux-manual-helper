---
title: "varnishreplay(1): HTTP traffic replay tool - Linux man page"
source: "https://linux.die.net/man/1/varnishreplay"
---

# varnishreplay(1) - Linux man page

## Name

varnishreplay - HTTP traffic replay tool

## Synopsis

varnishreplay [-D] -a address:port -r file

## Description

The varnishreplay utility parses varnish logs and attempts to reproduce the traffic. It is typcally used to *warm* up caches or various forms of testing.

The following options are available:

**-a** *backend*
: Send the traffic over tcp to this server, specified by an address and a port. This option is mandatory. Only IPV4 is supported at this time.

**-D**

Turn on debugging mode.
**-r** *file*
: Parse logs from this file. This option is mandatory.

## See Also

• **[varnishd](https://linux.die.net/man/1/varnishd)** (1)

• **[varnishlog](https://linux.die.net/man/1/varnishlog)** (1)

## History

The varnishreplay utility and this manual page were written by Cecilie Fritzvold and later updated by Per Buer.

## Copyright

This document is licensed under the same licence as Varnish itself. See LICENCE for details.

• Copyright © 2007 Linpro AS

• Copyright © 2010 Varnish Software AS

## Author

Cecilie Fritzvold, Per Buer