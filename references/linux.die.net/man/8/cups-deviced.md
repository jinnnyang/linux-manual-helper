---
title: "cups-deviced(8): cups device daemon - Linux man page"
source: "https://linux.die.net/man/8/cups-deviced"
---

# cups-deviced(8) - Linux man page

## Name

cups-deviced - cups device daemon

## Synopsis

**cups-deviced** *request-id* limit user-id options

## Description

*cups-deviced* polls the backends in */usr/lib/cups/backend* for a list of available devices. It is run by ***[cupsd](https://linux.die.net/man/8/cupsd)** (8)* in response to a *CUPS-Get-Devices* request. The output format is an IPP response message. The *request-id* argument is the request ID from the original IPP request, typically 1. The *limit* argument is the limit value from the original IPP request - 0 means no limit. The *user-id* argument is the requesting-user-name value from the original IPP request. Finally, the *options* argument is a space-delimited list of attributes ("name=value name=value ...") that were passed in with the request. Currently *cups-deviced* looks for the *requested-attributes* attribute and tailors the output accordingly.

## See Also

***[backend](https://linux.die.net/man/7/backend)** (7)* , ***[cupsd](https://linux.die.net/man/8/cupsd)** (8)* , ***[cupsd.conf](https://linux.die.net/man/5/cupsd.conf)** (5)* ,  
http://localhost:631/help

## Copyright

Copyright 2007-2009 by Apple Inc.

## Referenced By

**[jetpipe](https://linux.die.net/man/8/jetpipe)** (8)