---
title: "shorewall6-hosts(5): shorewall6 file - Linux man page"
source: "https://linux.die.net/man/5/shorewall6-hosts"
---

# shorewall6-hosts(5) - Linux man page

## Name

hosts - shorewall6 file

## Synopsis

**/etc/shorewall6/hosts**

## Description

This file is used to define zones in terms of subnets and/or individual IP addresses. Most simple setups don't need to (should not) place anything in this file.

The order of entries in this file is not significant in determining zone composition. Rather, the order that the zones are declared in **shorewall6-zones** [1] (5) determines the order in which the records in this file are interpreted.

: 
  **Warning**
  
  The only time that you need this file is when you have more than one zone connected through a single interface.
: 
  **Warning**
  
  If you have an entry for a zone and interface in **shorewall6-interfaces** [2] (5) then do not include any entries in this file for that same (zone, interface) pair.

The columns in the file are as follows (where the column name is followed by a different name in parentheses, the different name is used in the alternate specification syntax).

**ZONE** - *zone-name*
: The name of a zone declared in **shorewall6-zones** [1] (5). You may not list the firewall zone in this column.

****HOST** (S)** (hosts)- *interface* : **[** {[{ *address-or-range* [ **,** *address-or-range* ]...| **+** *ipset* }[ *exclusion* ] **]**
: The name of an interface defined in the **shorewall6-interfaces** [2] (5) file followed by a colon (":") and a comma-separated list whose elements are either:
: 1. The IPv6 *address* of a host.
: 2. A network in CIDR format.
: 3. An IP address range of the form *low.address* - *high.address* . Your kernel and ip6tables must have iprange match support.
: 4. The name of an *ipset* .
: 5. The word **dynamic** which makes the zone dynamic in that you can use the **shorewall add** and **shorewall delete** commands to change to composition of the zone. This capability was added in Shorewall 4.4.21.
: You may also exclude certain hosts through use of an *exclusion* (see **shorewall6-exclusion** [3] (5).

OPTIONS - [ *option* [ **,** *option* ]...]
: 
  An optional comma-separated list of options from the following list. The order in which you list the options is not significant but the list must have no embedded white space.
  
  **blacklist**
: Check packets arriving on this port against the **shorewall6-blacklist** [4] (5) file.
: **ipsec**
: The zone is accessed via a kernel 2.6 ipsec SA. Note that if the zone named in the ZONE column is specified as an IPSEC zone in the **shorewall6-zones** [1] (5) file then you do NOT need to specify the 'ipsec' option here.
: **mss** = *mss*
: Added in Shorewall 4.5.2. When present, causes the TCP mss for new connections to/from the hosts given in the **HOST** (S) column to be clamped at the specified *mss* .
: **routeback**
: shorewall6 should set up the infrastructure to pass packets from this/these address(es) back to themselves. This is necessary if hosts in this group use the services of a transparent proxy that is a member of the group or if DNAT is used to send requests originating from this group to a server in the group.
: **tcpflags**
: Packets arriving from these hosts are checked for certain illegal combinations of TCP flags. Packets found to have such a combination of flags are handled according to the setting of TCP_FLAGS_DISPOSITION after having been logged according to the setting of TCP_FLAGS_LOG_LEVEL.

## Files

/etc/shorewall6/hosts

## See Also

**[http://shorewall.net/configuration_file_basics.htm#Pairs](http://shorewall.net/configuration_file_basics.htm#Pairs)**

**[shorewall6](https://linux.die.net/man/8/shorewall6)** (8), **[shorewall6-accounting](https://linux.die.net/man/5/shorewall6-accounting)** (5), **[shorewall6-actions](https://linux.die.net/man/5/shorewall6-actions)** (5), **[shorewall6-blacklist](https://linux.die.net/man/5/shorewall6-blacklist)** (5), **[shorewall6-interfaces](https://linux.die.net/man/5/shorewall6-interfaces)** (5), **[shorewall6-maclist](https://linux.die.net/man/5/shorewall6-maclist)** (5), **shoewall6-netmap** (5), **[shorewall6-params](https://linux.die.net/man/5/shorewall6-params)** (5), **[shorewall6-policy](https://linux.die.net/man/5/shorewall6-policy)** (5), **[shorewall6-providers](https://linux.die.net/man/5/shorewall6-providers)** (5), **[shorewall6-rtrules](https://linux.die.net/man/5/shorewall6-rtrules)** (5), **[shorewall6-routestopped](https://linux.die.net/man/5/shorewall6-routestopped)** (5), **[shorewall6-rules](https://linux.die.net/man/5/shorewall6-rules)** (5), **[shorewall6.conf](https://linux.die.net/man/5/shorewall6.conf)** (5), **[shorewall6-secmarks](https://linux.die.net/man/5/shorewall6-secmarks)** (5), **[shorewall6-tcclasses](https://linux.die.net/man/5/shorewall6-tcclasses)** (5), **[shorewall6-tcdevices](https://linux.die.net/man/5/shorewall6-tcdevices)** (5), **[shorewall6-tcrules](https://linux.die.net/man/5/shorewall6-tcrules)** (5), **[shorewall6-tos](https://linux.die.net/man/5/shorewall6-tos)** (5), **[shorewall6-tunnels](https://linux.die.net/man/5/shorewall6-tunnels)** (5), **[shorewall-zones](https://linux.die.net/man/5/shorewall-zones)** (5)

## Notes

1.

shorewall6-zones
: [http://www.shorewall.net/manpages6/shorewall-zones.html](http://www.shorewall.net/manpages6/shorewall-zones.html)

2.

shorewall6-interfaces
: [http://www.shorewall.net/manpages6/shorewall-interfaces.html](http://www.shorewall.net/manpages6/shorewall-interfaces.html)

3.

shorewall6-exclusion
: [http://www.shorewall.net/manpages6/shorewall-exclusion.html](http://www.shorewall.net/manpages6/shorewall-exclusion.html)

4.

shorewall6-blacklist
: [http://www.shorewall.net/manpages6/shorewall-blacklist.html](http://www.shorewall.net/manpages6/shorewall-blacklist.html)

## Referenced By

**[shorewall6-blrules](https://linux.die.net/man/5/shorewall6-blrules)** (5), **[shorewall6-exclusion](https://linux.die.net/man/5/shorewall6-exclusion)** (5), **[shorewall6-ipsets](https://linux.die.net/man/5/shorewall6-ipsets)** (5), **[shorewall6-lite](https://linux.die.net/man/8/shorewall6-lite)** (8), **[shorewall6-lite-vardir](https://linux.die.net/man/5/shorewall6-lite-vardir)** (5), **[shorewall6-lite.conf](https://linux.die.net/man/5/shorewall6-lite.conf)** (5), **[shorewall6-modules](https://linux.die.net/man/5/shorewall6-modules)** (5), **[shorewall6-nesting](https://linux.die.net/man/5/shorewall6-nesting)** (5), **[shorewall6-notrack](https://linux.die.net/man/5/shorewall6-notrack)** (5), **[shorewall6-proxyndp](https://linux.die.net/man/5/shorewall6-proxyndp)** (5), **[shorewall6-route_rules](https://linux.die.net/man/5/shorewall6-route_rules)** (5), **[shorewall6-routes](https://linux.die.net/man/5/shorewall6-routes)** (5), **[shorewall6-tcinterfaces](https://linux.die.net/man/5/shorewall6-tcinterfaces)** (5), **[shorewall6-tcpri](https://linux.die.net/man/5/shorewall6-tcpri)** (5), **[shorewall6-vardir](https://linux.die.net/man/5/shorewall6-vardir)** (5), **[shorewall6-zones](https://linux.die.net/man/5/shorewall6-zones)** (5)