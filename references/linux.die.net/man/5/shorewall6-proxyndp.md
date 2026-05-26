---
title: shorewall6-proxyndp(5) - Linux man pagetemu
source: "https://linux.die.net/man/5/shorewall6-proxyndp"
---

# shorewall6-proxyndp(5) - Linux man page

## Name

proxyndp - Shorewall6 Proxy NDP file

## Synopsis

**/etc/shorewall6/proxyndp**

## Description

This file was added in Shoreall 4.4.16 and is used to define Proxy NDP. There is one entry in this file for each IPv6 address to be proxied.

The columns in the file are as follows.

**ADDRESS** - *address*

: IPv6 Address.

**INTERFACE** - *interface* (Optional)
: Local interface where system with the ip address in ADDRESS is connected. Only required when the HAVEROUTE column is left empty or is set to **no** or **No** .

**EXTERNAL** - *interface*
: External Interface to be used to access this system from the Internet.

**HAVEROUTE** - [ **-** | **Yes** | **No** ]
: If there is already a route from the firewall to the host whose address is given, enter **Yes** or **yes** in this column. Otherwise, enter **no** or **No** or leave the column empty and Shorewall will add the route for you. If Shorewall6 adds the route, its persistence depends on the value of the **PERSISTENT** column contains **Yes** ; otherwise, **shorewall6 stop** or **shorewall clear6** will delete the route.

**PERSISTENT** - [ **-** | **Yes** | **No** ]
: If HAVEROUTE is **No** or **no** , then the value of this column determines if the route added by Shorewall persists after a **shorewall6 stop** or a **shorewall6 clear** . If this column contains **Yes** or **yes** then the route persists; If the column is empty or contains **No** or **no** then the route is deleted by **shorewall6 stop** or **shorewall6 clear** .

## Example

Example 1:

: Host with IPv6 2001:470:b:227::44 is connected to interface eth1 and we want hosts attached via eth0 to be able to access it using that address.
: 
  ```
  #ADDRESS             INTERFACE       EXTERNAL
  2001:470:b:227::44   eth1            eth0
  ```

## Files

/etc/shorewall6/proxyndp

## See Also

**[http://shorewall.net/configuration_file_basics.htm#Pairs](http://shorewall.net/configuration_file_basics.htm#Pairs)**

**[shorewall6](https://linux.die.net/man/8/shorewall6)** (8), **[shorewall6-accounting](https://linux.die.net/man/5/shorewall6-accounting)** (5), **[shorewall6-actions](https://linux.die.net/man/5/shorewall6-actions)** (5), **[shorewall6-blacklist](https://linux.die.net/man/5/shorewall6-blacklist)** (5), **[shorewall6-exclusion](https://linux.die.net/man/5/shorewall6-exclusion)** (5), **[shorewall6-hosts](https://linux.die.net/man/5/shorewall6-hosts)** (5), **[shorewall6-interfaces](https://linux.die.net/man/5/shorewall6-interfaces)** (5), **[shorewall6-maclist](https://linux.die.net/man/5/shorewall6-maclist)** (5), **[shorewall6-nesting](https://linux.die.net/man/5/shorewall6-nesting)** (5), **shoewall6-netmap** (5), **[shorewall6-params](https://linux.die.net/man/5/shorewall6-params)** (5), **[shorewall6-policy](https://linux.die.net/man/5/shorewall6-policy)** (5), **[shorewall6-providers](https://linux.die.net/man/5/shorewall6-providers)** (5), **[shorewall6-rtrules](https://linux.die.net/man/5/shorewall6-rtrules)** (5), **[shorewall6-routestopped](https://linux.die.net/man/5/shorewall6-routestopped)** (5), **[shorewall6-rules](https://linux.die.net/man/5/shorewall6-rules)** (5), **[shorewall6.conf](https://linux.die.net/man/5/shorewall6.conf)** (5), **[shorewall6-secmarks](https://linux.die.net/man/5/shorewall6-secmarks)** (5), **[shorewall6-tcclasses](https://linux.die.net/man/5/shorewall6-tcclasses)** (5), **[shorewall6-tcdevices](https://linux.die.net/man/5/shorewall6-tcdevices)** (5), **[shorewall6-tcrules](https://linux.die.net/man/5/shorewall6-tcrules)** (5), **[shorewall6-tos](https://linux.die.net/man/5/shorewall6-tos)** (5), **[shorewall6-tunnels](https://linux.die.net/man/5/shorewall6-tunnels)** (5), **[shorewall6-zones](https://linux.die.net/man/5/shorewall6-zones)** (5)

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFpeuTg3oywcsJhShV5kdtM&pixel=true) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ6wlvlNiDoL-v4mAdY-cldj5WNtarOZq4BLllflysDrHZ6lnJCaMdSpu4OwqdTYWDKeryFghKfUpItD8f4dl6QyuYfvQ)