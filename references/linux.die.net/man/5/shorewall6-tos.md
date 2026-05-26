---
title: shorewall6-tos(5) - Linux man page
source: "https://linux.die.net/man/5/shorewall6-tos"
---

# shorewall6-tos(5) - Linux man page

## Name

tos - Shorewall6 Type of Service rules file

## Synopsis

**/etc/shorewall6/tos**

## Description

This file defines rules for setting Type Of Service (TOS). Its use is deprecated, beginning in Shorewall 4.5.1, in favor of the TOS target in **shorewall6-tcrules** [1] (5).

The columns in the file are as follows.

**SOURCE** - { **all** | *address* ]| **all** : *address* | **$FW** }

: 
  If **all** , may optionally be followed by ":" and an IP address, a MAC address, a subnet specification or the name of an interface.
  
  Example: all:2002:ce7c::92b4:1::2
  
  MAC addresses must be prefixed with "~" and use "-" as a separator.
  
  Example: ~00-A0-C9-15-39-78

**DEST** - { **all** | *address* ]| **all** : *address* }
: Example: 2002:ce7c::92b4:1::2

**PROTOCOL** - *proto-name-or-number*
: Protocol name or number.

**SOURCE **PORT** (S)** - {-| *port* | *lowport* **:** *highport* }
: Source port or port range. If all ports, use "-".

**DEST **PORT** (S)** - {-| *port* | *lowport* **:** *highport* }
: Destination port or port range. If all ports, use "-"

**TOS** - *tos*
: Must be one of the following;
: 
  ```
  tos-minimize-delay  (16)
           tos-maximize-throughput  (8)
           tos-maximize-reliability  (4)
           tos-minimize-cost  (2)
           tos-normal-service  (0)
  ```

**MARK** - [ **!** ] *value* [/ *mask* ][ **:C** ]
: 
  If you don't want to define a test but need to specify anything in the following columns, place a "-" in this field.
  
  !
: Inverts the test (not equal)
: *value*
: Value of the packet or connection mark.
: *mask*
: A mask to be applied to the mark before testing.
: **:C**
: Designates a connection mark. If omitted, the packet mark's value is tested.

## Files

/etc/shorewall6/tos

## See Also

**[http://shorewall.net/configuration_file_basics.htm#Pairs](http://shorewall.net/configuration_file_basics.htm#Pairs)**

**[shorewall6](https://linux.die.net/man/8/shorewall6)** (8), **[shorewall6-accounting](https://linux.die.net/man/5/shorewall6-accounting)** (5), **[shorewall6-actions](https://linux.die.net/man/5/shorewall6-actions)** (5), **[shorewall6-blacklist](https://linux.die.net/man/5/shorewall6-blacklist)** (5), **[shorewall6-hosts](https://linux.die.net/man/5/shorewall6-hosts)** (5), **[shorewall6-interfaces](https://linux.die.net/man/5/shorewall6-interfaces)** (5), **[shorewall6-maclist](https://linux.die.net/man/5/shorewall6-maclist)** (5), **shoewall6-netmap** (5), **[shorewall6-params](https://linux.die.net/man/5/shorewall6-params)** (5), **[shorewall6-policy](https://linux.die.net/man/5/shorewall6-policy)** (5), **[shorewall6-providers](https://linux.die.net/man/5/shorewall6-providers)** (5), **[shorewall6-rtrules](https://linux.die.net/man/5/shorewall6-rtrules)** (5), **[shorewall6-routestopped](https://linux.die.net/man/5/shorewall6-routestopped)** (5), **[shorewall6-rules](https://linux.die.net/man/5/shorewall6-rules)** (5), **[shorewall6.conf](https://linux.die.net/man/5/shorewall6.conf)** (5), **[shorewall6-secmarks](https://linux.die.net/man/5/shorewall6-secmarks)** (5), **[shorewall6-tcclasses](https://linux.die.net/man/5/shorewall6-tcclasses)** (5), **[shorewall6-tcdevices](https://linux.die.net/man/5/shorewall6-tcdevices)** (5), **[shorewall6-tcrules](https://linux.die.net/man/5/shorewall6-tcrules)** (5), **[shorewall6-tunnels](https://linux.die.net/man/5/shorewall6-tunnels)** (5), **[shorewall6-zones](https://linux.die.net/man/5/shorewall6-zones)** (5)

## Notes

1.

shorewall6-tcrules
: [http://www.shorewall.net/manpages6/shorewall6-tcrules.html](http://www.shorewall.net/manpages6/shorewall6-tcrules.html)

## Referenced By

**[shorewall6-blrules](https://linux.die.net/man/5/shorewall6-blrules)** (5), **[shorewall6-exclusion](https://linux.die.net/man/5/shorewall6-exclusion)** (5), **[shorewall6-ipsets](https://linux.die.net/man/5/shorewall6-ipsets)** (5), **[shorewall6-lite](https://linux.die.net/man/8/shorewall6-lite)** (8), **[shorewall6-lite-vardir](https://linux.die.net/man/5/shorewall6-lite-vardir)** (5), **[shorewall6-lite.conf](https://linux.die.net/man/5/shorewall6-lite.conf)** (5), **[shorewall6-modules](https://linux.die.net/man/5/shorewall6-modules)** (5), **[shorewall6-nesting](https://linux.die.net/man/5/shorewall6-nesting)** (5), **[shorewall6-notrack](https://linux.die.net/man/5/shorewall6-notrack)** (5), **[shorewall6-proxyndp](https://linux.die.net/man/5/shorewall6-proxyndp)** (5), **[shorewall6-route_rules](https://linux.die.net/man/5/shorewall6-route_rules)** (5), **[shorewall6-routes](https://linux.die.net/man/5/shorewall6-routes)** (5), **[shorewall6-tcinterfaces](https://linux.die.net/man/5/shorewall6-tcinterfaces)** (5), **[shorewall6-tcpri](https://linux.die.net/man/5/shorewall6-tcpri)** (5), **[shorewall6-vardir](https://linux.die.net/man/5/shorewall6-vardir)** (5)