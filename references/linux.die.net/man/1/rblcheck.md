---
title: "rblcheck(1): DNSBL lookup utility - Linux man pagetemu"
source: "https://linux.die.net/man/1/rblcheck"
---

# rblcheck(1) - Linux man page

## Name

rblckeck - DNSBL lookup utility

## Synopsys

**rblcheck** [ **-s** *zone* ] [ **-S** *zone-file* ] [ **-c** ] [ **-tmvq** ] [ **-n** *nsaddr* ] *address* ...

## Description

**rblcheck** is a simple command-line to perform DNSBL (DNS-based blocklists) lookups. For every IP address (or a name, in which case it will be resolved to an address first), the utility verifies whenever it is listed in a (list of) DNS blocklists specified with **-s** or **-S** options, optionally obtains text assotiated with the listing (usually it is either some description about the reason of the listing or an URL referring to such a description), and displays results on standard output.

The program is implemented on top of ***[udns](https://linux.die.net/man/3/udns)** (3)* library.

## Options

The following options are recognized by **rblcheck** :

**-s *zone***
: add the given *zone* DNSBL name to the list of active zones.

**-S *zone-file***
: add list of zones from the named *zone-file* to the list of active zones (the file specifies one zone as the first word on a line, empty lines and lines starting with '#' character are ignored).

**-c**
: reset active zone list.

**-v**
: be more verbose, produce more detailed output.

**-q**
: the opposite for **-v** -- produce less detailed output.

**-t**
: obtain text for listed addresses.

**-n *nsaddr***
: Use the given nameserver (given as IPv4 or IPv6 address) instead of the default. The same effect may be achieved by setting $NSCACHEIP environment variable.

**-m**
: stop after first hit, ie after the first address which is found to be listed.

**-h**
: print short help and exit.

If no **-s** , **-S** and **-c** options are given, **rblcheck** will try to obtain list of zones using $RBLCHECK_ZONES environment variable, or ~/.rblcheckrc, or /etc/rblckechrc files, in that order. If no zones are found, it will exit unsuccessefully.

## Return Value

When no addresses given are listed and no errors occured, **rblcheck** exits with code 0. If at least one address is listed, **rblcheck** returns 100. In case of DNS errors, **rblcheck** returns 2.

## Environment

**$RBLCHECK_ZONES**
: if no **-s** , **-S** or **-c** option is given, **rblcheck** tries this variable to obtain list of DNSBL zones to check against.

## Files

$HOME/.rblcheckrc and /etc/rblcheckrc
: if no **-s** , **-S** or **-c** option is given, and no $RBLCHECK_ZONES environment variable is set, **rblcheck** will try the two files (the first one that exists) to obtain list of DNSBL zones to check against. Each line specifies one zone (only first word in each line is used). Empty lines and lines starting with '#' character are ignored.

## See Also

***[dnsget](https://linux.die.net/man/1/dnsget)** (1) **[resolv.conf](https://linux.die.net/man/5/resolv.conf)** (5) **[udns](https://linux.die.net/man/3/udns)** (3)* .

## Author

This program and manual pages are written by Michael Tokarev. '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFPLomHgUS_qDO69FI0mBU0&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTwssbGpJZfwgiyQJND_z44O4Te124GWx0D85sbjR5jXjhmgizdDeedtWSMqN6G4DhU_sgfIwhEfrFJWWyKccx61NxqYw)