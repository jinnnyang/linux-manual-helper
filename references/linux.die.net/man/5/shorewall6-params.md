---
title: shorewall6-params(5) - Linux man page
source: "https://linux.die.net/man/5/shorewall6-params"
---

# shorewall6-params(5) - Linux man page

## Name

params - Shorewall6 parameters file

## Synopsis

**/etc/shorewall6/params**

## Description

Assign any shell variables that you need in this file. The file is always processed by /bin/sh or by the shell specified through SHOREWALL_SHELL in **shorewall6.conf** [1] (5) so the full range of shell capabilities may be used.

It is suggested that variable names begin with an upper case letter to distinguish them from variables used internally within the Shorewall programs

The following variable names must be avoided. Those in **bold font** must be avoided in all Shorewall versions; those in regular font must be avoided in versions prior to 4.4.8.

: **Any option from** **shorewall6.conf** [1] **(5)**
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
  NET_OPTIONS=dhcp,nosmurfs
  ```

Example **shorewall6-interfaces** [2] (5) file.
: 
  ```
  ZONE    INTERFACE       BROADCAST       OPTIONS
  net     $NET_IF         -               $NET_OPTIONS
  ```

This is the same as if the interfaces file had contained:
: 
  ```
  ZONE    INTERFACE       BROADCAST       OPTIONS
  net     eth0            -               dhcp,nosmurfs
  ```

## Files

/etc/shorewall6/params

## See Also

**[http://www.shorewall.net/configuration_file_basics.htm#Variables](http://www.shorewall.net/configuration_file_basics.htm#Variables)** [3]

**[shorewall6](https://linux.die.net/man/8/shorewall6)** (8), **[shorewall6-accounting](https://linux.die.net/man/5/shorewall6-accounting)** (5), **[shorewall6-actions](https://linux.die.net/man/5/shorewall6-actions)** (5), **[shorewall6-blacklist](https://linux.die.net/man/5/shorewall6-blacklist)** (5), **[shorewall6-hosts](https://linux.die.net/man/5/shorewall6-hosts)** (5), **[shorewall6-interfaces](https://linux.die.net/man/5/shorewall6-interfaces)** (5), **[shorewall6-maclist](https://linux.die.net/man/5/shorewall6-maclist)** (5), **[shorewall6-policy](https://linux.die.net/man/5/shorewall6-policy)** (5), **[shorewall6-providers](https://linux.die.net/man/5/shorewall6-providers)** (5), **[shorewall6-rtrules](https://linux.die.net/man/5/shorewall6-rtrules)** (5), **[shorewall6-routestopped](https://linux.die.net/man/5/shorewall6-routestopped)** (5), **[shorewall6-rules](https://linux.die.net/man/5/shorewall6-rules)** (5), **[shorewall6.conf](https://linux.die.net/man/5/shorewall6.conf)** (5), **[shorewall6-secmarks](https://linux.die.net/man/5/shorewall6-secmarks)** (5), **[shorewall6-tcclasses](https://linux.die.net/man/5/shorewall6-tcclasses)** (5), **[shorewall6-tcdevices](https://linux.die.net/man/5/shorewall6-tcdevices)** (5), **[shorewall6-tcrules](https://linux.die.net/man/5/shorewall6-tcrules)** (5), **[shorewall6-tos](https://linux.die.net/man/5/shorewall6-tos)** (5), **[shorewall6-tunnels](https://linux.die.net/man/5/shorewall6-tunnels)** (5), **[shorewall6-zones](https://linux.die.net/man/5/shorewall6-zones)** (5)

## Notes

1.

shorewall6.conf
: [http://www.shorewall.net/manpages6/shorewall6.conf.html](http://www.shorewall.net/manpages6/shorewall6.conf.html)

2.

shorewall6-interfaces
: [http://www.shorewall.net/manpages6/shorewall6-interfaces.html](http://www.shorewall.net/manpages6/shorewall6-interfaces.html)

3.

[http://www.shorewall.net/configuration_file_basics.htm#Variables](http://www.shorewall.net/configuration_file_basics.htm#Variables)
: [http://www.shorewall.net/configuration_file_basics.htm#Variables](http://www.shorewall.net/configuration_file_basics.htm#Variables)?

## Referenced By

**[shorewall6-blrules](https://linux.die.net/man/5/shorewall6-blrules)** (5), **[shorewall6-exclusion](https://linux.die.net/man/5/shorewall6-exclusion)** (5), **[shorewall6-ipsets](https://linux.die.net/man/5/shorewall6-ipsets)** (5), **[shorewall6-lite](https://linux.die.net/man/8/shorewall6-lite)** (8), **[shorewall6-lite-vardir](https://linux.die.net/man/5/shorewall6-lite-vardir)** (5), **[shorewall6-lite.conf](https://linux.die.net/man/5/shorewall6-lite.conf)** (5), **[shorewall6-modules](https://linux.die.net/man/5/shorewall6-modules)** (5), **[shorewall6-nesting](https://linux.die.net/man/5/shorewall6-nesting)** (5), **[shorewall6-notrack](https://linux.die.net/man/5/shorewall6-notrack)** (5), **[shorewall6-proxyndp](https://linux.die.net/man/5/shorewall6-proxyndp)** (5), **[shorewall6-route_rules](https://linux.die.net/man/5/shorewall6-route_rules)** (5), **[shorewall6-routes](https://linux.die.net/man/5/shorewall6-routes)** (5), **[shorewall6-tcinterfaces](https://linux.die.net/man/5/shorewall6-tcinterfaces)** (5), **[shorewall6-tcpri](https://linux.die.net/man/5/shorewall6-tcpri)** (5), **[shorewall6-vardir](https://linux.die.net/man/5/shorewall6-vardir)** (5)