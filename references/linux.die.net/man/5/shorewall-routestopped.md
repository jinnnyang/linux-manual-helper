---
title: shorewall-routestopped(5) - Linux man page
source: "https://linux.die.net/man/5/shorewall-routestopped"
---

# shorewall-routestopped(5) - Linux man page

## Name

routestopped - The Shorewall file that governs what traffic flows through the firewall while it is in the 'stopped' state.

## Synopsis

**/etc/shorewall/routestopped**

## Description

This file is used to define the hosts that are accessible when the firewall is stopped or is being stopped.

: 
  **Warning**
  
  Changes to this file do not take effect until after the next **shorewall start** or **shorewall restart** command.

The columns in the file are as follows (where the column name is followed by a different name in parentheses, the different name is used in the alternate specification syntax).

**INTERFACE** - *interface*
: Interface through which **host** (s) communicate with the firewall

****HOST** (S)** (hosts) - [ **-** | *address* [, *address* ]...]
: 
  Optional. Comma-separated list of IP/subnet addresses. If your kernel and iptables include iprange match support, IP address ranges are also allowed.
  
  If left empty or supplied as "-", 0.0.0.0/0 is assumed.

**OPTIONS** - [ **-** | *option* [ **,** *option* ]...]
: 
  Optional. A comma-separated list of options. The order of the options is not important but the list can contain no embedded whitespace. The currently-supported options are:
  
  **routeback**
: Set up a rule to ACCEPT traffic from these hosts back to themselves. Beginning with Shorewall 4.4.9, this option is automatically set if **routeback** is specified in **shorewall-interfaces** [1] (5) or if the rules compiler detects that the interface is a bridge.
: **source**
: Allow traffic from these hosts to ANY destination. Without this option or the **dest** option, only traffic from this host to other listed hosts (and the firewall) is allowed. If **source** is specified then **routeback** is redundant.
: **dest**
: Allow traffic to these hosts from ANY source. Without this option or the **source** option, only traffic from this host to other listed hosts (and the firewall) is allowed. If **dest** is specified then **routeback** is redundant.
: notrack
: The traffic will be exempted from conntection tracking.

PROTO (Optional) - *protocol-name-or-number*
: Protocol.

DEST **PORT** (S) (dport) - *service-name/port-number-list*
: Optional. A comma-separated list of port numbers and/or service names from /etc/services. May also include port ranges of the form *low-port* : *high-port* if your kernel and iptables include port range support.

SOURCE **PORT** (S) (sport) - *service-name/port-number-list*
: Optional. A comma-separated list of port numbers and/or service names from /etc/services. May also include port ranges of the form *low-port* : *high-port* if your kernel and iptables include port range support.
: 
  **Note**
  
  The **source** and **dest** options work best when used in conjunction with ADMINISABSENTMINDED=Yes in **shorewall.conf** [2] (5).

## Example

Example 1:

: 
  ```
  #INTERFACE       HOST (S)                 OPTIONS         PROTO          DEST       SOURCE
          #                                                                       PORT (S)     PORT (S)
          eth2            192.168.1.0/24
          eth0            192.0.2.44
          br0             -                       routeback
          eth3            -                       source
          eth4            -                       notrack        41
  ```

## Files

/etc/shorewall/routestopped

## See Also

**[http://shorewall.net/starting_and_stopping_shorewall.htm](http://shorewall.net/starting_and_stopping_shorewall.htm)**

**[http://shorewall.net/configuration_file_basics.htm#Pairs](http://shorewall.net/configuration_file_basics.htm#Pairs)**

**[shorewall](https://linux.die.net/man/8/shorewall)** (8), **[shorewall-accounting](https://linux.die.net/man/5/shorewall-accounting)** (5), **[shorewall-actions](https://linux.die.net/man/5/shorewall-actions)** (5), **[shorewall-blacklist](https://linux.die.net/man/5/shorewall-blacklist)** (5), **[shorewall-hosts](https://linux.die.net/man/5/shorewall-hosts)** (5), **shorewall_interfaces** (5), **[shorewall-ipsets](https://linux.die.net/man/5/shorewall-ipsets)** (5), **[shorewall-maclist](https://linux.die.net/man/5/shorewall-maclist)** (5), **[shorewall-masq](https://linux.die.net/man/5/shorewall-masq)** (5), **[shorewall-nat](https://linux.die.net/man/5/shorewall-nat)** (5), **[shorewall-netmap](https://linux.die.net/man/5/shorewall-netmap)** (5), **[shorewall-params](https://linux.die.net/man/5/shorewall-params)** (5), **[shorewall-policy](https://linux.die.net/man/5/shorewall-policy)** (5), **[shorewall-providers](https://linux.die.net/man/5/shorewall-providers)** (5), **[shorewall-proxyarp](https://linux.die.net/man/5/shorewall-proxyarp)** (5), **[shorewall-rtrules](https://linux.die.net/man/5/shorewall-rtrules)** (5), **[shorewall-rules](https://linux.die.net/man/5/shorewall-rules)** (5), **[shorewall.conf](https://linux.die.net/man/5/shorewall.conf)** (5), **[shorewall-secmarks](https://linux.die.net/man/5/shorewall-secmarks)** (5), **[shorewall-tcclasses](https://linux.die.net/man/5/shorewall-tcclasses)** (5), **[shorewall-tcdevices](https://linux.die.net/man/5/shorewall-tcdevices)** (5), **[shorewall-tcrules](https://linux.die.net/man/5/shorewall-tcrules)** (5), **[shorewall-tos](https://linux.die.net/man/5/shorewall-tos)** (5), **[shorewall-tunnels](https://linux.die.net/man/5/shorewall-tunnels)** (5), **[shorewall-zones](https://linux.die.net/man/5/shorewall-zones)** (5)

## Notes

1.

shorewall-interfaces
: [http://www.shorewall.net/manpages/shorewall-interfaces.html](http://www.shorewall.net/manpages/shorewall-interfaces.html)

2.

shorewall.conf
: [http://www.shorewall.net/manpages/shorewall.conf.html](http://www.shorewall.net/manpages/shorewall.conf.html)

## Referenced By

**[shorewall-blrules](https://linux.die.net/man/5/shorewall-blrules)** (5), **[shorewall-ecn](https://linux.die.net/man/5/shorewall-ecn)** (5), **[shorewall-exclusion](https://linux.die.net/man/5/shorewall-exclusion)** (5), **[shorewall-init](https://linux.die.net/man/8/shorewall-init)** (8), **[shorewall-interfaces](https://linux.die.net/man/5/shorewall-interfaces)** (5), **[shorewall-lite](https://linux.die.net/man/8/shorewall-lite)** (8), **[shorewall-lite-vardir](https://linux.die.net/man/5/shorewall-lite-vardir)** (5), **[shorewall-lite.conf](https://linux.die.net/man/5/shorewall-lite.conf)** (5), **[shorewall-modules](https://linux.die.net/man/5/shorewall-modules)** (5), **[shorewall-nesting](https://linux.die.net/man/5/shorewall-nesting)** (5), **[shorewall-notrack](https://linux.die.net/man/5/shorewall-notrack)** (5), **[shorewall-route_rules](https://linux.die.net/man/5/shorewall-route_rules)** (5), **[shorewall-routes](https://linux.die.net/man/5/shorewall-routes)** (5), **[shorewall-tcfilters](https://linux.die.net/man/5/shorewall-tcfilters)** (5), **[shorewall-tcinterfaces](https://linux.die.net/man/5/shorewall-tcinterfaces)** (5), **[shorewall-tcpri](https://linux.die.net/man/5/shorewall-tcpri)** (5), **[shorewall-vardir](https://linux.die.net/man/5/shorewall-vardir)** (5)