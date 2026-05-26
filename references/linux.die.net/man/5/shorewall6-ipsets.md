---
title: shorewall6-ipsets(5) - Linux man page
source: "https://linux.die.net/man/5/shorewall6-ipsets"
---

# shorewall6-ipsets(5) - Linux man page

## Name

ipsets - Specifying the name if an ipset in Shorewall6 configuration files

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

/etc/shorewall6/accounting

/etc/shorewall6/blacklist

/etc/shorewall6/hosts -- **Note:** Multiple matches enclosed in +[...] may not be used in this file.

/etc/shorewall6/maclist -- **Note:** Multiple matches enclosed in +[...] may not be used in this file.

/etc/shorewall6/rules

/etc/shorewall6/secmarks

/etc/shorewall6/tcrules

## See Also

**[shorewall6](https://linux.die.net/man/8/shorewall6)** (8), **[shorewall6-actions](https://linux.die.net/man/5/shorewall6-actions)** (5), **[shorewall6-blacklist](https://linux.die.net/man/5/shorewall6-blacklist)** (5), **[shorewall6-hosts](https://linux.die.net/man/5/shorewall6-hosts)** (5), **[shorewall6-interfaces](https://linux.die.net/man/5/shorewall6-interfaces)** (5), **[shorewall6-maclist](https://linux.die.net/man/5/shorewall6-maclist)** (5), **shoewall6-netmap** (5), **[shorewall6-params](https://linux.die.net/man/5/shorewall6-params)** (5), **[shorewall6-policy](https://linux.die.net/man/5/shorewall6-policy)** (5), **[shorewall6-providers](https://linux.die.net/man/5/shorewall6-providers)** (5), **[shorewall6-rtrules](https://linux.die.net/man/5/shorewall6-rtrules)** (5), **[shorewall6-routestopped](https://linux.die.net/man/5/shorewall6-routestopped)** (5), **[shorewall6-rules](https://linux.die.net/man/5/shorewall6-rules)** (5), **[shorewall6.conf](https://linux.die.net/man/5/shorewall6.conf)** (5), **[shorewall6-secmarks](https://linux.die.net/man/5/shorewall6-secmarks)** (5), **[shorewall6-tcclasses](https://linux.die.net/man/5/shorewall6-tcclasses)** (5), **[shorewall6-tcdevices](https://linux.die.net/man/5/shorewall6-tcdevices)** (5), **[shorewall6-tcrules](https://linux.die.net/man/5/shorewall6-tcrules)** (5), **[shorewall6-tos](https://linux.die.net/man/5/shorewall6-tos)** (5), **[shorewall6-tunnels](https://linux.die.net/man/5/shorewall6-tunnels)** (5), **[shorewall6-zones](https://linux.die.net/man/5/shorewall6-zones)** (5)

## Notes

1.

shorewall-exclusion
: [http://www.shorewall.net/manpages6/shorewall-exclusion.html](http://www.shorewall.net/manpages6/shorewall-exclusion.html)

## Referenced By

**[shorewall6-lite](https://linux.die.net/man/8/shorewall6-lite)** (8)