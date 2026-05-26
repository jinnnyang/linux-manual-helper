---
title: heartbeat(8) - Linux man page
source: "https://linux.die.net/man/8/heartbeat"
---

# heartbeat(8) - Linux man page

## Name

heartbeat - Heartbeat subsystem for High-Availability Linux

## Description

heartbeat is a basic heartbeat subsystem for Linux-HA. It will run scripts at initialisation, and when machines go up or down. This version will also perform IP address takeover using gratuitous ARPs. It works correctly for a 2-node configuration, and is extensible to larger configurations.

It implements the following kinds of heartbeats:

: • UDP/IP broadcast;
: • UDP/IP multicast;
: • UDP/IP unicast;
: • Bidirectional Serial Rings ("raw" serial ports) - this type is deprecated and should no longer be used;
: • special "ping" heartbeats for routers, etc. - this type has been superseded by functionality in **pacemaker** () and should no longer be used.

Comprehensive documentation on heartbeat is available in the Heartbeat User's Guide. If this documentation is not installed on your system, it can be found at [http://linux-ha.org/](http://linux-ha.org/).

## Options

The following options are supported by heartbeat:

**-d**

: Increment debugging level. Higher levels are more verbose.

**-r**
: 
  Reload heartbeat. This option is functionally identical to sending a running heartbeat process a HUP signal. If the configuration has not changed, then this option is essentially a no-op. If **[ha.cf](https://linux.die.net/man/5/ha.cf)** (5) or **[authkeys](https://linux.die.net/man/5/authkeys)** (5) has changed, then heartbeat will re-read these files and update its configuration.
  
  This option may not be used together with **-R** .

**-k**
: Kill (stop) heartbeat.

**-s**
: Report heartbeat status.

**-R**
: Heartbeat restart exec flag (internal use only). May not be used with **-r** .

**-C**
: Heartbeat current resource state for restart (internal use only). Only valid with **-R** .

**-V**
: Print out heartbeat version.

Note that most of these options are used for supporting the heartbeat init script, which provides the conventional start, stop, status and restart options (among others). It is recommended to use this rather than invoking the heartbeat command directly.

## See Also

**[ha.cf](https://linux.die.net/man/5/ha.cf)** (5), **[authkeys](https://linux.die.net/man/5/authkeys)** (5)

## Authors

**Alan Robertson** <[alanr@unix.sh](mailto:alanr@unix.sh)>

: heartbeat

**Juan Pedro Paredes Caballero** <[juampe@retemail.es](mailto:juampe@retemail.es)>
: man page

**Simon Horman** <[horms@verge.net.au](mailto:horms@verge.net.au)>
: man page

**Florian Haas** <[florian.haas@linbit.com](mailto:florian.haas@linbit.com)>
: man page

## Referenced By

**[apphbd](https://linux.die.net/man/8/apphbd)** (8), **[cl_status](https://linux.die.net/man/1/cl_status)** (1), **[drbdlinks](https://linux.die.net/man/8/drbdlinks)** (8), **[hb_addnode](https://linux.die.net/man/1/hb_addnode)** (1), **[hb_delnode](https://linux.die.net/man/1/hb_delnode)** (1), **[hb_standby](https://linux.die.net/man/1/hb_standby)** (1), **[hb_takeover](https://linux.die.net/man/1/hb_takeover)** (1)