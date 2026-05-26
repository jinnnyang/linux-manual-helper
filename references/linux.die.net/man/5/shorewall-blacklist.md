---
title: shorewall-blacklist(5) - Linux man pagetemu
source: "https://linux.die.net/man/5/shorewall-blacklist"
---

# shorewall-blacklist(5) - Linux man page

## Name

blacklist - Shorewall Blacklist file

## Synopsis

**/etc/shorewall/blacklist**

## Description

The blacklist file is used to perform static blacklisting. You can blacklist by source address (IP or MAC), or by application.

The columns in the file are as follows (where the column name is followed by a different name in parentheses, the different name is used in the alternate specification syntax).

**ADDRESS/SUBNET** (networks) - { **-** | **~** *mac-address* | *ip-address* | *address-range* | **+** *ipset* }

: 
  Host address, network address, MAC address, IP address range (if your kernel and iptables contain iprange match support) or ipset name prefaced by "+" (if your kernel supports ipset match). Exclusion ( **shorewall-exclusion** [1] (5)) is supported.
  
  MAC addresses must be prefixed with "~" and use "-" as a separator.
  
  Example: ~00-A0-C9-15-39-78
  
  A dash ("-") in this column means that any source address will match. This is useful if you want to blacklist a particular application using entries in the PROTOCOL and PORTS columns.

**PROTOCOL** (proto) - { **-** |[!] *protocol-number* |[!] *protocol-name* }
: Optional - If specified, must be a protocol number or a protocol name from **[protocols](https://linux.die.net/man/5/protocols)** (5).

**PORTS** - { **-** |[!] *port-name-or-number* [, *port-name-or-number* ]...}
: Optional - may only be specified if the protocol is TCP (6) or UDP (17). A comma-separated list of destination port numbers or service names from **[services](https://linux.die.net/man/5/services)** (5).

OPTIONS - {-|{dst|src|whitelist|audit}[,...]}
: Optional - added in 4.4.12. If specified, indicates whether traffic *from* ADDRESS/SUBNET ( **src** ) or traffic *to* ADDRESS/SUBNET ( **dst** ) should be blacklisted. The default is **src** . If the ADDRESS/SUBNET column is empty, then this column has no effect on the generated rule.
: **Note**  
  In Shorewall 4.4.12, the keywords from and to were used in place of src and dst respectively. Blacklisting was still restricted to traffic *arriving* on an interface that has the 'blacklist' option set. So to block traffic from your local network to an internet host, you had to specify **blacklist** on your internal interface in **shorewall-interfaces** [2] (5).
: **Note**  
  Beginning with Shorewall 4.4.13, entries are applied based on the **blacklist** setting in **shorewall-zones** [3] (5):
: 1. 'blacklist' in the OPTIONS or IN_OPTIONS column. Traffic from this zone is passed against the entries in this file that have the **src** option (specified or defaulted).
: 2. 'blacklist' in the OPTIONS or OUT_OPTIONS column. Traffic to this zone is passed against the entries in this file that have the **dst** option.
: 
  In Shorewall 4.4.20, the **whitelist** option was added. When **whitelist** is specified, packets/connections that match the entry are not matched against the remaining entries in the file.
  
  The **audit** option was also added in 4.4.20 and causes packets matching the entry to be audited. The **audit** option may not be specified in whitelist entries and require AUDIT_TARGET support in the kernel and iptables.

## Example

Example 1:

: To block DNS queries from address 192.0.2.126:
: 
  ```
  #ADDRESS/SUBNET         PROTOCOL        PORT
          192.0.2.126             udp             53
  ```

Example 2:
: To block some of the nuisance applications:
: 
  ```
  #ADDRESS/SUBNET         PROTOCOL        PORT
          -                       udp             1024:1033,1434
          -                       tcp             57,1433,1434,2401,2745,3127,3306,3410,4899,5554,6101,8081,9898
  ```

## Files

/etc/shorewall/blacklist

## See Also

**[http://shorewall.net/blacklisting_support.htm](http://shorewall.net/blacklisting_support.htm)**

**[http://shorewall.net/configuration_file_basics.htm#Pairs](http://shorewall.net/configuration_file_basics.htm#Pairs)**

**[shorewall](https://linux.die.net/man/8/shorewall)** (8), **[shorewall-accounting](https://linux.die.net/man/5/shorewall-accounting)** (5), **[shorewall-actions](https://linux.die.net/man/5/shorewall-actions)** (5), **[shorewall-hosts](https://linux.die.net/man/5/shorewall-hosts)** (5), **shorewall_interfaces** (5), **[shorewall-ipsets](https://linux.die.net/man/5/shorewall-ipsets)** (5), **[shorewall-maclist](https://linux.die.net/man/5/shorewall-maclist)** (5), **[shorewall-masq](https://linux.die.net/man/5/shorewall-masq)** (5), **[shorewall-nat](https://linux.die.net/man/5/shorewall-nat)** (5), **[shorewall-netmap](https://linux.die.net/man/5/shorewall-netmap)** (5), **[shorewall-params](https://linux.die.net/man/5/shorewall-params)** (5), **[shorewall-policy](https://linux.die.net/man/5/shorewall-policy)** (5), **[shorewall-providers](https://linux.die.net/man/5/shorewall-providers)** (5), **[shorewall-proxyarp](https://linux.die.net/man/5/shorewall-proxyarp)** (5), **[shorewall-rtrules](https://linux.die.net/man/5/shorewall-rtrules)** (5), **[shorewall-routestopped](https://linux.die.net/man/5/shorewall-routestopped)** (5), **[shorewall-rules](https://linux.die.net/man/5/shorewall-rules)** (5), **[shorewall.conf](https://linux.die.net/man/5/shorewall.conf)** (5), **[shorewall-secmarks](https://linux.die.net/man/5/shorewall-secmarks)** (5), **[shorewall-tcclasses](https://linux.die.net/man/5/shorewall-tcclasses)** (5), **[shorewall-tcdevices](https://linux.die.net/man/5/shorewall-tcdevices)** (5), **[shorewall-tcrules](https://linux.die.net/man/5/shorewall-tcrules)** (5), **[shorewall-tos](https://linux.die.net/man/5/shorewall-tos)** (5), **[shorewall-tunnels](https://linux.die.net/man/5/shorewall-tunnels)** (5), **[shorewall-zones](https://linux.die.net/man/5/shorewall-zones)** (5)

## Notes

1.

shorewall-exclusion
: [http://www.shorewall.net/manpages/shorewall-exclusion.html](http://www.shorewall.net/manpages/shorewall-exclusion.html)

2.

shorewall-interfaces
: [http://www.shorewall.net/manpages/shorewall-interfaces.html](http://www.shorewall.net/manpages/shorewall-interfaces.html)

3.

shorewall-zones
: [http://www.shorewall.net/manpages/shorewall-zones.html](http://www.shorewall.net/manpages/shorewall-zones.html)

## Referenced By

**[shorewall-ecn](https://linux.die.net/man/5/shorewall-ecn)** (5), **[shorewall-exclusion](https://linux.die.net/man/5/shorewall-exclusion)** (5), **[shorewall-init](https://linux.die.net/man/8/shorewall-init)** (8), **[shorewall-interfaces](https://linux.die.net/man/5/shorewall-interfaces)** (5), **[shorewall-lite](https://linux.die.net/man/8/shorewall-lite)** (8), **[shorewall-lite-vardir](https://linux.die.net/man/5/shorewall-lite-vardir)** (5), **[shorewall-lite.conf](https://linux.die.net/man/5/shorewall-lite.conf)** (5), **[shorewall-modules](https://linux.die.net/man/5/shorewall-modules)** (5), **[shorewall-nesting](https://linux.die.net/man/5/shorewall-nesting)** (5), **[shorewall-notrack](https://linux.die.net/man/5/shorewall-notrack)** (5), **[shorewall-route_rules](https://linux.die.net/man/5/shorewall-route_rules)** (5), **[shorewall-routes](https://linux.die.net/man/5/shorewall-routes)** (5), **[shorewall-tcfilters](https://linux.die.net/man/5/shorewall-tcfilters)** (5), **[shorewall-tcinterfaces](https://linux.die.net/man/5/shorewall-tcinterfaces)** (5), **[shorewall-tcpri](https://linux.die.net/man/5/shorewall-tcpri)** (5), **[shorewall-vardir](https://linux.die.net/man/5/shorewall-vardir)** (5) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEOtOlQ64MXeXX3gU-cEMzMQ&pixel=true) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)