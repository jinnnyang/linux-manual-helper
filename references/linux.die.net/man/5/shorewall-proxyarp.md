---
title: "shorewall-proxyarp(5): Shorewall Proxy ARP file - Linux man page"
source: "https://linux.die.net/man/5/shorewall-proxyarp"
---

# shorewall-proxyarp(5) - Linux man page

## Name

proxyarp - Shorewall Proxy ARP file

## Synopsis

**/etc/shorewall/proxyarp**

## Description

This file is used to define Proxy ARP. There is one entry in this file for each IP address to be proxied.

The columns in the file are as follows.

**ADDRESS** - *address*

: IP Address.

**INTERFACE** - *interface* (Optional as of Shorewall 4.4.16)
: Local interface where system with the ip address in ADDRESS is connected. This column is only required when HAVEROUTE is set to **No** ( **no** ) or is left empty.

**EXTERNAL** - *interface*
: External Interface to be used to access this system from the Internet.

**HAVEROUTE** - [ **-** | **Yes** | **No** ]
: If there is already a route from the firewall to the host whose address is given, enter **Yes** or **yes** in this column. Otherwise, enter **no** or **No** or leave the column empty and Shorewall will add the route for you. If Shorewall adds the route, its persistence depends on the value of the **PERSISTENT** column contains **Yes** ; otherwise, **shorewall stop** or **shorewall clear** will delete the route.

**PERSISTENT** - [ **-** | **Yes** | **No** ]
: If HAVEROUTE is **No** or **no** , then the value of this column determines if the route added by Shorewall persists after a **shorewall stop** or a **shorewall clear** . If this column contains **Yes** or **yes** then the route persists; If the column is empty or contains **No** or **no** then the route is deleted by **shorewall stop** or **shorewall clear** .

## Example

Example 1:

: Host with IP 155.186.235.6 is connected to interface eth1 and we want hosts attached via eth0 to be able to access it using that address.
: 
  ```
  #ADDRESS        INTERFACE       EXTERNAL
  155.186.235.6   eth1            eth0
  ```

## Files

/etc/shorewall/proxyarp

## See Also

**[http://shorewall.net/ProxyARP.htm](http://shorewall.net/ProxyARP.htm)**

**[http://shorewall.net/configuration_file_basics.htm#Pairs](http://shorewall.net/configuration_file_basics.htm#Pairs)**

**[shorewall](https://linux.die.net/man/8/shorewall)** (8), **[shorewall-accounting](https://linux.die.net/man/5/shorewall-accounting)** (5), **[shorewall-actions](https://linux.die.net/man/5/shorewall-actions)** (5), **[shorewall-blacklist](https://linux.die.net/man/5/shorewall-blacklist)** (5), **[shorewall-hosts](https://linux.die.net/man/5/shorewall-hosts)** (5), **shorewall_interfaces** (5), **[shorewall-ipsets](https://linux.die.net/man/5/shorewall-ipsets)** (5), **[shorewall-maclist](https://linux.die.net/man/5/shorewall-maclist)** (5), **[shorewall-masq](https://linux.die.net/man/5/shorewall-masq)** (5), **[shorewall-nat](https://linux.die.net/man/5/shorewall-nat)** (5), **[shorewall-netmap](https://linux.die.net/man/5/shorewall-netmap)** (5), **[shorewall-params](https://linux.die.net/man/5/shorewall-params)** (5), **[shorewall-policy](https://linux.die.net/man/5/shorewall-policy)** (5), **[shorewall-providers](https://linux.die.net/man/5/shorewall-providers)** (5), **[shorewall-rtrules](https://linux.die.net/man/5/shorewall-rtrules)** (5), **[shorewall-routestopped](https://linux.die.net/man/5/shorewall-routestopped)** (5), **[shorewall-rules](https://linux.die.net/man/5/shorewall-rules)** (5), **[shorewall.conf](https://linux.die.net/man/5/shorewall.conf)** (5), **[shorewall-secmarks](https://linux.die.net/man/5/shorewall-secmarks)** (5), **[shorewall-tcclasses](https://linux.die.net/man/5/shorewall-tcclasses)** (5), **[shorewall-tcdevices](https://linux.die.net/man/5/shorewall-tcdevices)** (5), **[shorewall-tcrules](https://linux.die.net/man/5/shorewall-tcrules)** (5), **[shorewall-tos](https://linux.die.net/man/5/shorewall-tos)** (5), **[shorewall-tunnels](https://linux.die.net/man/5/shorewall-tunnels)** (5), **[shorewall-zones](https://linux.die.net/man/5/shorewall-zones)** (5)

## Referenced By

**[shorewall-ecn](https://linux.die.net/man/5/shorewall-ecn)** (5), **[shorewall-exclusion](https://linux.die.net/man/5/shorewall-exclusion)** (5), **[shorewall-init](https://linux.die.net/man/8/shorewall-init)** (8), **[shorewall-interfaces](https://linux.die.net/man/5/shorewall-interfaces)** (5), **[shorewall-lite](https://linux.die.net/man/8/shorewall-lite)** (8), **[shorewall-lite-vardir](https://linux.die.net/man/5/shorewall-lite-vardir)** (5), **[shorewall-lite.conf](https://linux.die.net/man/5/shorewall-lite.conf)** (5), **[shorewall-modules](https://linux.die.net/man/5/shorewall-modules)** (5), **[shorewall-nesting](https://linux.die.net/man/5/shorewall-nesting)** (5), **[shorewall-notrack](https://linux.die.net/man/5/shorewall-notrack)** (5), **[shorewall-route_rules](https://linux.die.net/man/5/shorewall-route_rules)** (5), **[shorewall-routes](https://linux.die.net/man/5/shorewall-routes)** (5), **[shorewall-tcfilters](https://linux.die.net/man/5/shorewall-tcfilters)** (5), **[shorewall-tcinterfaces](https://linux.die.net/man/5/shorewall-tcinterfaces)** (5), **[shorewall-tcpri](https://linux.die.net/man/5/shorewall-tcpri)** (5), **[shorewall-vardir](https://linux.die.net/man/5/shorewall-vardir)** (5)