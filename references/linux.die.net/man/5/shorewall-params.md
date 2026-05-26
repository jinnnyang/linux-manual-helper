---
title: "shorewall-params(5): Shorewall parameters file - Linux man page"
source: "https://linux.die.net/man/5/shorewall-params"
---

# shorewall-params(5) - Linux man page

## Name

params - Shorewall parameters file

## Synopsis

**/etc/shorewall/params**

## Description

Assign any shell variables that you need in this file. The file is always processed by /bin/sh or by the shell specified through SHOREWALL_SHELL in **shorewall.conf** [1] (5) so the full range of shell capabilities may be used.

It is suggested that variable names begin with an upper case letter to distinguish them from variables used internally within the Shorewall programs

The following variable names must be avoided. Those in **bold font** must be avoided in all Shorewall versions; those in regular font must be avoided in versions prior to 4.4.8.

: **Any option from** **shorewall.conf** [1] **(5)**
: **COMMAND**
: **CONFDIR**
: DEBUG
: ECHO_E
: ECHO_N
: EXPORT
: FAST
: FILEMODE
: HOSTNAME
: IPT_OPTIONS
: NOROUTES
: PREVIEW
: PRODUCT
: PROFILE
: PURGE
: RECOVERING
: RESTOREPATH
: RING_BELL
: **SHAREDIR**
: **Any name beginning with SHOREWALL_ or SW_**
: STOPPING
: TEST
: TIMESTAMP
: USE_VERBOSITY
: **VARDIR**
: VERBOSE
: VERBOSE_OFFSET
: VERSION

Example params file:
: 
  ```
  NET_IF=eth0
  NET_BCAST=130.252.100.255
  NET_OPTIONS=routefilter,norfc1918
  ```

Example **shorewall-interfaces** [2] (5) file.
: 
  ```
  ZONE    INTERFACE       BROADCAST       OPTIONS
  net     $NET_IF         $NET_BCAST      $NET_OPTIONS
  ```

This is the same as if the interfaces file had contained:
: 
  ```
  ZONE    INTERFACE       BROADCAST       OPTIONS
  net     eth0            130.252.100.255 routefilter,norfc1918
  ```

## Files

/etc/shorewall/params

## See Also

**[http://www.shorewall.net/configuration_file_basics.htm#Variables](http://www.shorewall.net/configuration_file_basics.htm#Variables)** [3]

**[shorewall](https://linux.die.net/man/8/shorewall)** (8), **[shorewall-accounting](https://linux.die.net/man/5/shorewall-accounting)** (5), **[shorewall-actions](https://linux.die.net/man/5/shorewall-actions)** (5), **[shorewall-blacklist](https://linux.die.net/man/5/shorewall-blacklist)** (5), **[shorewall-hosts](https://linux.die.net/man/5/shorewall-hosts)** (5), **shorewall_interfaces** (5), **[shorewall-ipsets](https://linux.die.net/man/5/shorewall-ipsets)** (5), **[shorewall-maclist](https://linux.die.net/man/5/shorewall-maclist)** (5), **[shorewall-masq](https://linux.die.net/man/5/shorewall-masq)** (5), **[shorewall-nat](https://linux.die.net/man/5/shorewall-nat)** (5), **[shorewall-netmap](https://linux.die.net/man/5/shorewall-netmap)** (5), **[shorewall-policy](https://linux.die.net/man/5/shorewall-policy)** (5), **[shorewall-providers](https://linux.die.net/man/5/shorewall-providers)** (5), **[shorewall-proxyarp](https://linux.die.net/man/5/shorewall-proxyarp)** (5), **[shorewall-rtrules](https://linux.die.net/man/5/shorewall-rtrules)** (5), **[shorewall-routestopped](https://linux.die.net/man/5/shorewall-routestopped)** (5), **[shorewall-rules](https://linux.die.net/man/5/shorewall-rules)** (5), **[shorewall.conf](https://linux.die.net/man/5/shorewall.conf)** (5), **[shorewall-secmarks](https://linux.die.net/man/5/shorewall-secmarks)** (5), **[shorewall-tcclasses](https://linux.die.net/man/5/shorewall-tcclasses)** (5), **[shorewall-tcdevices](https://linux.die.net/man/5/shorewall-tcdevices)** (5), **[shorewall-tcrules](https://linux.die.net/man/5/shorewall-tcrules)** (5), **[shorewall-tos](https://linux.die.net/man/5/shorewall-tos)** (5), **[shorewall-tunnels](https://linux.die.net/man/5/shorewall-tunnels)** (5), **[shorewall-zones](https://linux.die.net/man/5/shorewall-zones)** (5)

## Notes

1.

shorewall.conf
: [http://www.shorewall.net/manpages/shorewall.conf.html](http://www.shorewall.net/manpages/shorewall.conf.html)

2.

shorewall-interfaces
: [http://www.shorewall.net/manpages/shorewall-interfaces.html](http://www.shorewall.net/manpages/shorewall-interfaces.html)

3.

[http://www.shorewall.net/configuration_file_basics.htm#Variables](http://www.shorewall.net/configuration_file_basics.htm#Variables)
: [http://www.shorewall.net/configuration_file_basics.htm#Variables](http://www.shorewall.net/configuration_file_basics.htm#Variables)?

## Referenced By

**[shorewall-blrules](https://linux.die.net/man/5/shorewall-blrules)** (5), **[shorewall-ecn](https://linux.die.net/man/5/shorewall-ecn)** (5), **[shorewall-exclusion](https://linux.die.net/man/5/shorewall-exclusion)** (5), **[shorewall-init](https://linux.die.net/man/8/shorewall-init)** (8), **[shorewall-interfaces](https://linux.die.net/man/5/shorewall-interfaces)** (5), **[shorewall-lite](https://linux.die.net/man/8/shorewall-lite)** (8), **[shorewall-lite-vardir](https://linux.die.net/man/5/shorewall-lite-vardir)** (5), **[shorewall-lite.conf](https://linux.die.net/man/5/shorewall-lite.conf)** (5), **[shorewall-modules](https://linux.die.net/man/5/shorewall-modules)** (5), **[shorewall-nesting](https://linux.die.net/man/5/shorewall-nesting)** (5), **[shorewall-notrack](https://linux.die.net/man/5/shorewall-notrack)** (5), **[shorewall-route_rules](https://linux.die.net/man/5/shorewall-route_rules)** (5), **[shorewall-routes](https://linux.die.net/man/5/shorewall-routes)** (5), **[shorewall-tcfilters](https://linux.die.net/man/5/shorewall-tcfilters)** (5), **[shorewall-tcinterfaces](https://linux.die.net/man/5/shorewall-tcinterfaces)** (5), **[shorewall-tcpri](https://linux.die.net/man/5/shorewall-tcpri)** (5), **[shorewall-vardir](https://linux.die.net/man/5/shorewall-vardir)** (5)