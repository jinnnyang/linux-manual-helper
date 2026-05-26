---
title: airinvclient(1) - Linux man page
source: "https://linux.die.net/man/1/airinvclient"
---

# airinvclient(1) - Linux man page

## Name

AirInvClient - ZeroMQ-based client binary, mainly used to test the server mode of AirInv

## Synopsis

**AirInvClient** [--prefix] [-v|--version] [-h|--help] [-b|--builtin] [-f|--for_schedule] [-i|--inventory <path-to-inventory-input-file>] [-s|--schedule <path-to-schedule-input-file>] [-o|--ond <path-to-ond-input-file>] [-y|--yield <path-to-yield-input-file>] [-t|--protocol <server network='' protocol>=''>] [-a|--address <server host='' address>=''>] [-p|--port <server host='' port>=''>] [-l|--log <path-to-output-log-file>]

## Description

*AirInvClient* is a small program sending and receiving simple JSON-formatted messages to the ZeroMQ-based server (AirInvServer). The aim of that client is to test that the AirInv server is up and running, and that it receives and sends JSON requests.

*AirInvClient* does not accept any option for now. Do not hesitate to contribute!

## See Also

****[airinv](https://linux.die.net/man/1/airinv)** (1)** , ****[airinvserver](https://linux.die.net/man/1/airinvserver)** (1)** , **[airinv-config](https://linux.die.net/man/1/airinv-config)** (1), **[airinv-library](https://linux.die.net/man/3/airinv-library)** (3)

## Support

Please report any bugs to [https://sourceforge.net/apps/trac/airinv/report](https://sourceforge.net/apps/trac/airinv/report)

## Copyright

Copyright © 2009-2011 Denis Arnaud

See the COPYING file for more information on the (LGPLv2+) license, or directly on Internet:  
[http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html](http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html)

## Referenced By

**[airinv_parseinventory](https://linux.die.net/man/1/airinv_parseinventory)** (1)