---
title: shorewall-ipsets(5) - Linux man page
source: "https://linux.die.net/man/5/shorewall-ipsets"
---

# shorewall-ipsets(5) - Linux man page

## Name

ipsets - Specifying the name if an ipset in Shorewall configuration files

## Synopsis

**+** *ipsetname*

**+** *ipsetname* **[** *flag* **,...]**
**+[ipsetname,...]**

## Description

Note: In the above syntax descriptions, the square brackets ("[]") are to be taken literally rather than as meta-characters.

In most places where a network address may be entered, an ipset may be substituted. Set names must be prefixed by the character "+", must start with a letter and may be composed of alphanumeric characters, "-" and "_".

Whether the set is matched against the packet source or destination is determined by which column the set name appears (SOURCE or DEST). For those set types that specify a tupple, two alternative syntaxes are available:

: [ *number* ] - Indicates that 'src' or 'dst' should repleated number times. Example: myset[2].
: [ *flag* ,...] where *flag* is **src** or **dst** . Example: myset[src,dst].

In a SOURCE column, the following pairs are equivalent:
: • +myset[2] and +myset[src,src]

In a DEST column, the following paris are equivalent:
: • +myset[2] and +myset[dst,dst]

Beginning with Shorewall 4.4.14, multiple source or destination matches may be specified by enclosing the set names within +[...]. The set names need not be prefixed with '+'. When such a list of sets is specified, matching packets must match all of the listed sets.

For information about set lists and exclusion, see **shorewall-exclusion** [1] (5).

## Examples

+myset

+myset[src]

+myset[2]

+[myset1,myset2[dst]]

## Files

/etc/shorewall/accounting

/etc/shorewall/blacklist

/etc/shorewall/hosts -- **Note:** Multiple matches enclosed in +[...] may not be used in this file.

/etc/shorewall/maclist -- **Note:** Multiple matches enclosed in +[...] may not be used in this file.

/etc/shorewall/masq

/etc/shorewall/rules

/etc/shorewall/secmarks

/etc/shorewall/tcrules

## See Also

**[shorewall](https://linux.die.net/man/8/shorewall)** (8), **[shorewall-accounting](https://linux.die.net/man/5/shorewall-accounting)** (5), **[shorewall-actions](https://linux.die.net/man/5/shorewall-actions)** (5), **[shorewall-blacklist](https://linux.die.net/man/5/shorewall-blacklist)** (5), **[shorewall-hosts](https://linux.die.net/man/5/shorewall-hosts)** (5), **shorewall_interfaces** (5), **[shorewall-maclist](https://linux.die.net/man/5/shorewall-maclist)** (5), **[shorewall-masq](https://linux.die.net/man/5/shorewall-masq)** (5), **[shorewall-nat](https://linux.die.net/man/5/shorewall-nat)** (5), **[shorewall-netmap](https://linux.die.net/man/5/shorewall-netmap)** (5), **[shorewall-params](https://linux.die.net/man/5/shorewall-params)** (5), **[shorewall-policy](https://linux.die.net/man/5/shorewall-policy)** (5), **[shorewall-providers](https://linux.die.net/man/5/shorewall-providers)** (5), **[shorewall-proxyarp](https://linux.die.net/man/5/shorewall-proxyarp)** (5), **[shorewall-rtrules](https://linux.die.net/man/5/shorewall-rtrules)** (5), **[shorewall-routestopped](https://linux.die.net/man/5/shorewall-routestopped)** (5), **[shorewall-rules](https://linux.die.net/man/5/shorewall-rules)** (5), **[shorewall.conf](https://linux.die.net/man/5/shorewall.conf)** (5), **[shorewall-secmarks](https://linux.die.net/man/5/shorewall-secmarks)** (5), **[shorewall-tcclasses](https://linux.die.net/man/5/shorewall-tcclasses)** (5), **[shorewall-tcdevices](https://linux.die.net/man/5/shorewall-tcdevices)** (5), **[shorewall-tcrules](https://linux.die.net/man/5/shorewall-tcrules)** (5), **[shorewall-tos](https://linux.die.net/man/5/shorewall-tos)** (5), **[shorewall-tunnels](https://linux.die.net/man/5/shorewall-tunnels)** (5), **[shorewall-zones](https://linux.die.net/man/5/shorewall-zones)** (5)

## Notes

1.

shorewall-exclusion
: [http://www.shorewall.net/manpages/shorewall-exclusion.html](http://www.shorewall.net/manpages/shorewall-exclusion.html)

## Referenced By

**[shorewall-ecn](https://linux.die.net/man/5/shorewall-ecn)** (5), **[shorewall-exclusion](https://linux.die.net/man/5/shorewall-exclusion)** (5), **[shorewall-init](https://linux.die.net/man/8/shorewall-init)** (8), **[shorewall-lite](https://linux.die.net/man/8/shorewall-lite)** (8), **[shorewall-modules](https://linux.die.net/man/5/shorewall-modules)** (5), **[shorewall-nesting](https://linux.die.net/man/5/shorewall-nesting)** (5), **[shorewall-notrack](https://linux.die.net/man/5/shorewall-notrack)** (5), **[shorewall-route_rules](https://linux.die.net/man/5/shorewall-route_rules)** (5), **[shorewall-routes](https://linux.die.net/man/5/shorewall-routes)** (5), **[shorewall-tcfilters](https://linux.die.net/man/5/shorewall-tcfilters)** (5), **[shorewall-tcinterfaces](https://linux.die.net/man/5/shorewall-tcinterfaces)** (5), **[shorewall-tcpri](https://linux.die.net/man/5/shorewall-tcpri)** (5), **[shorewall-vardir](https://linux.die.net/man/5/shorewall-vardir)** (5)