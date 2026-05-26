---
title: shorewall6-actions(5) - Linux man page
source: "https://linux.die.net/man/5/shorewall6-actions"
---

# shorewall6-actions(5) - Linux man page

## Name

actions - shorewall6 action declaration file

## Synopsis

**/etc/shorewall6/actions**

## Description

This file allows you to define new ACTIONS for use in rules (see ****[shorewall6-rules](https://linux.die.net/man/5/shorewall6-rules)** (5)** [1] ). You define the ip6tables rules to be performed in an ACTION in /etc/shorewall6/action. *action-name* .

ACTION names should begin with an upper-case letter to distinguish them from Shorewall-generated chain names and be composed of letters, digits or numbers. If you intend to log from the action then the name must be no longer than 11 characters in length if you use the standard LOGFORMAT.

## Files

/etc/shorewall6/actions

## See Also

**[http://shorewall.net/Actions.html](http://shorewall.net/Actions.html)**

**[shorewall6](https://linux.die.net/man/8/shorewall6)** (8), **[shorewall6-accounting](https://linux.die.net/man/5/shorewall6-accounting)** (5), **[shorewall6-blacklist](https://linux.die.net/man/5/shorewall6-blacklist)** (5), **[shorewall6-hosts](https://linux.die.net/man/5/shorewall6-hosts)** (5), **[shorewall6-interfaces](https://linux.die.net/man/5/shorewall6-interfaces)** (5), **[shorewall6-maclist](https://linux.die.net/man/5/shorewall6-maclist)** (5), **shoewall6-netmap** (5), **[shorewall6-params](https://linux.die.net/man/5/shorewall6-params)** (5), **[shorewall6-policy](https://linux.die.net/man/5/shorewall6-policy)** (5), **[shorewall6-providers](https://linux.die.net/man/5/shorewall6-providers)** (5), **[shorewall6-rtrules](https://linux.die.net/man/5/shorewall6-rtrules)** (5), **[shorewall6-routestopped](https://linux.die.net/man/5/shorewall6-routestopped)** (5), **[shorewall6-rules](https://linux.die.net/man/5/shorewall6-rules)** (5), **[shorewall6.conf](https://linux.die.net/man/5/shorewall6.conf)** (5), **[shorewall6-secmarks](https://linux.die.net/man/5/shorewall6-secmarks)** (5), **[shorewall6-tcclasses](https://linux.die.net/man/5/shorewall6-tcclasses)** (5), **[shorewall6-tcdevices](https://linux.die.net/man/5/shorewall6-tcdevices)** (5), **[shorewall6-tcrules](https://linux.die.net/man/5/shorewall6-tcrules)** (5), **[shorewall6-tos](https://linux.die.net/man/5/shorewall6-tos)** (5), **[shorewall6-tunnels](https://linux.die.net/man/5/shorewall6-tunnels)** (5), **[shorewall-zones](https://linux.die.net/man/5/shorewall-zones)** (5)

## Notes

1.

**[shorewall6-rules](https://linux.die.net/man/5/shorewall6-rules)** (5)
: [http://www.shorewall.net/manpages6/shorewall-rules.html](http://www.shorewall.net/manpages6/shorewall-rules.html)

## Referenced By

**[shorewall6-blrules](https://linux.die.net/man/5/shorewall6-blrules)** (5), **[shorewall6-exclusion](https://linux.die.net/man/5/shorewall6-exclusion)** (5), **[shorewall6-ipsets](https://linux.die.net/man/5/shorewall6-ipsets)** (5), **[shorewall6-lite](https://linux.die.net/man/8/shorewall6-lite)** (8), **[shorewall6-lite-vardir](https://linux.die.net/man/5/shorewall6-lite-vardir)** (5), **[shorewall6-lite.conf](https://linux.die.net/man/5/shorewall6-lite.conf)** (5), **[shorewall6-modules](https://linux.die.net/man/5/shorewall6-modules)** (5), **[shorewall6-nesting](https://linux.die.net/man/5/shorewall6-nesting)** (5), **[shorewall6-notrack](https://linux.die.net/man/5/shorewall6-notrack)** (5), **[shorewall6-proxyndp](https://linux.die.net/man/5/shorewall6-proxyndp)** (5), **[shorewall6-route_rules](https://linux.die.net/man/5/shorewall6-route_rules)** (5), **[shorewall6-routes](https://linux.die.net/man/5/shorewall6-routes)** (5), **[shorewall6-tcinterfaces](https://linux.die.net/man/5/shorewall6-tcinterfaces)** (5), **[shorewall6-tcpri](https://linux.die.net/man/5/shorewall6-tcpri)** (5), **[shorewall6-vardir](https://linux.die.net/man/5/shorewall6-vardir)** (5), **[shorewall6-zones](https://linux.die.net/man/5/shorewall6-zones)** (5)