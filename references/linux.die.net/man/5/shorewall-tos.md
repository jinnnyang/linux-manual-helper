---
title: shorewall-tos(5) - Linux man page
source: "https://linux.die.net/man/5/shorewall-tos"
---

# shorewall-tos(5) - Linux man page

## Name

tos - Shorewall Type of Service rules file

## Synopsis

**/etc/shorewall/tos**

## Description

This file defines rules for setting Type Of Service (TOS). Its use is deprecated, beginning in Shorewall 4.5.1, in favor of the TOS target in **shorewall-tcrules** [1] (5).

The columns in the file are as follows (where the column name is followed by a different name in parentheses, the different name is used in the alternate specification syntax).

**SOURCE** - { **all** | *address* ]| **all** : *address* | **$FW** }

: 
  If **all** , may optionally be followed by ":" and an IP address, a MAC address, a subnet specification or the name of an interface.
  
  Example: all:192.168.2.3
  
  MAC addresses must be prefixed with "~" and use "-" as a separator.
  
  Example: ~00-A0-C9-15-39-78

**DEST** - { **all** | *address* ]| **all** : *address* }
: Example: 192.168.2.3

**PROTOCOL** (proto) - *proto-name-or-number*
: Protocol name or number.

**SOURCE **PORT** (S)** (sport) - {-| *port* | *lowport* **:** *highport* }
: Source port or port range. If all ports, use "-".

**DEST **PORT** (S)** (dport) - {-| *port* | *lowport* **:** *highport* }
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

/etc/shorewall/tos

## See Also

**[http://shorewall.net/configuration_file_basics.htm#Pairs](http://shorewall.net/configuration_file_basics.htm#Pairs)**

**[shorewall](https://linux.die.net/man/8/shorewall)** (8), **[shorewall-accounting](https://linux.die.net/man/5/shorewall-accounting)** (5), **[shorewall-actions](https://linux.die.net/man/5/shorewall-actions)** (5), **[shorewall-blacklist](https://linux.die.net/man/5/shorewall-blacklist)** (5), **[shorewall-hosts](https://linux.die.net/man/5/shorewall-hosts)** (5), **shorewall_interfaces** (5), **[shorewall-ipsets](https://linux.die.net/man/5/shorewall-ipsets)** (5), **[shorewall-maclist](https://linux.die.net/man/5/shorewall-maclist)** (5), **[shorewall-masq](https://linux.die.net/man/5/shorewall-masq)** (5), **[shorewall-nat](https://linux.die.net/man/5/shorewall-nat)** (5), **[shorewall-netmap](https://linux.die.net/man/5/shorewall-netmap)** (5), **[shorewall-params](https://linux.die.net/man/5/shorewall-params)** (5), **[shorewall-policy](https://linux.die.net/man/5/shorewall-policy)** (5), **[shorewall-providers](https://linux.die.net/man/5/shorewall-providers)** (5), **[shorewall-proxyarp](https://linux.die.net/man/5/shorewall-proxyarp)** (5), **[shorewall-rtrules](https://linux.die.net/man/5/shorewall-rtrules)** (5), **[shorewall-routestopped](https://linux.die.net/man/5/shorewall-routestopped)** (5), **[shorewall-rules](https://linux.die.net/man/5/shorewall-rules)** (5), **[shorewall.conf](https://linux.die.net/man/5/shorewall.conf)** (5), **[shorewall-secmarks](https://linux.die.net/man/5/shorewall-secmarks)** (5), **[shorewall-tcclasses](https://linux.die.net/man/5/shorewall-tcclasses)** (5), **[shorewall-tcdevices](https://linux.die.net/man/5/shorewall-tcdevices)** (5), **[shorewall-tcrules](https://linux.die.net/man/5/shorewall-tcrules)** (5), **[shorewall-tunnels](https://linux.die.net/man/5/shorewall-tunnels)** (5), **[shorewall-zones](https://linux.die.net/man/5/shorewall-zones)** (5)

## Notes

1.

shorewall-tcrules
: [http://www.shorewall.net/manpages/shorewall-tcrules.html](http://www.shorewall.net/manpages/shorewall-tcrules.html)

## Referenced By

**[shorewall-blrules](https://linux.die.net/man/5/shorewall-blrules)** (5), **[shorewall-ecn](https://linux.die.net/man/5/shorewall-ecn)** (5), **[shorewall-exclusion](https://linux.die.net/man/5/shorewall-exclusion)** (5), **[shorewall-init](https://linux.die.net/man/8/shorewall-init)** (8), **[shorewall-interfaces](https://linux.die.net/man/5/shorewall-interfaces)** (5), **[shorewall-lite](https://linux.die.net/man/8/shorewall-lite)** (8), **[shorewall-lite-vardir](https://linux.die.net/man/5/shorewall-lite-vardir)** (5), **[shorewall-lite.conf](https://linux.die.net/man/5/shorewall-lite.conf)** (5), **[shorewall-modules](https://linux.die.net/man/5/shorewall-modules)** (5), **[shorewall-nesting](https://linux.die.net/man/5/shorewall-nesting)** (5), **[shorewall-notrack](https://linux.die.net/man/5/shorewall-notrack)** (5), **[shorewall-route_rules](https://linux.die.net/man/5/shorewall-route_rules)** (5), **[shorewall-routes](https://linux.die.net/man/5/shorewall-routes)** (5), **[shorewall-tcfilters](https://linux.die.net/man/5/shorewall-tcfilters)** (5), **[shorewall-tcinterfaces](https://linux.die.net/man/5/shorewall-tcinterfaces)** (5), **[shorewall-tcpri](https://linux.die.net/man/5/shorewall-tcpri)** (5), **[shorewall-vardir](https://linux.die.net/man/5/shorewall-vardir)** (5)