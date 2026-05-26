---
title: globus-rls-admin(8) - Linux man pagetemutemu
source: "https://linux.die.net/man/8/globus-rls-admin"
---

# globus-rls-admin(8) - Linux man page

## Name

globus-rls-admin - Replica Location Service Administration

## Synopsis

**globus-rls-admin** *-A|-a|-C* option value|-c option|-D|-d|-e|-p|-q|-r|-S|-s|-t timeout|-u|-v [ *rli* ] [ *pattern* ] [ *server* ]

## Description

The program **globus-rls-admin** performs administrative operations on a RLS server (see ***[globus-rls-server](https://linux.die.net/man/8/globus-rls-server)** (8)* ).

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEO2QcnE_KBQhOJQQC-HKNA0&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRLAwnDy5v1C1ZTE2TukmejrN6WIDMe5L0apR8-xO8Is7pTYJpUqMkJ6ArYImww4spV7m122kV0ojHffy-tj6enIY_Dkg)

**-A**
: Add *rli* to list of RLI servers updated by an LRC *server* using Bloom filters. Note that partitions are not supported with Bloom filters, the LRC *server* maintains one Bloom filter for all LFNs in its database, which is sent to all RLI servers configured to receive Bloom filter updates with this option.

**-a**
: Add *rli* and optionally *pattern* to the list of RLI servers that the LRC *server* sends updates to (using a list of LFNs). If *pattern* is specified then only LFNs matching it will be sent to *rli.* If *rli* is added with no patterns, then it is sent all updates. Pattern matching is done using standard Unix file globbing (see ***[fnmatch](https://linux.die.net/man/3/fnmatch)** (3)* or ***[sh](https://linux.die.net/man/1/sh)** (1)* ).

**-C option value**
: Set server *option* to *value.* Note this does not update the configuration file, the next time the server is restarted the configuration change will be lost.

**-c option**
: Retrieve configuration value for specified option from server. If *option* is "all" then all options are retrieved.

**-D**
: Remove *rli* and *pattern* from list of RLI servers that the RLI *server* sends updates to. If *pattern* is not specified then all entries for *rli* are removed. Note if all patterns are removed separately then *rli* is sent all updates. To stop any updates from being sent to *rli* do not specify *pattern*

**-d**
: Remove *rli* and *pattern* from list of RLI servers that the LRC *server* sends updates to. If *pattern* is not specified then all entries for *rli* are removed. Note if all patterns are removed separately then *rli* is sent all updates. To stop any updates from being sent to *rli* do not specify *pattern*

**-e**
: Clear LRC database. Removes all lfn,pfn mappings.

**-p**
: Verifies that the *server* is responding.

**-q**
: Cause RLS *server* to exit.

**-r**
: Add *rli* and optionally *pattern* to the list of RLI servers that the RLI *server* sends updates to. If *pattern* is specified then only LFNs matching it will be sent to *rli.* If *rli* is added with no patterns, then it is sent all updates. Pattern matching is done using standard Unix file globbing (see ***[fnmatch](https://linux.die.net/man/3/fnmatch)** (3)* or ***[sh](https://linux.die.net/man/1/sh)** (1)* ).

**-S**
: Show statistics and other information gathered by RLS server. Intended to be input into GRIS.

**-s**
: Show list of RLI servers and patterns being sent updates by the LRC *server.* If *rli* or *pattern* are not specified they are considered wildcards.

**-t timeout**
: Set timeout (in seconds) for RLS server requests. Default is 30 seconds.

**-u**
: Cause LRC server to immediately start full softstate updates to any RLI servers previously added with the -a option.

**-v**
: Show version and exit.

## See Also

***[globus-rls-server](https://linux.die.net/man/8/globus-rls-server)** (8)* , globus_rls_client man pages '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEO2QcnE_KBQhOJQQC-HKNA0&pixel=true) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT4LTJyvZf3XJVdwU51fegqBijx0xah7HH1GdeOzPFxK1nTRFYM0zQRxHGouqzhO8-oNzpOgldhY7AAxrnOovBmA4SOCQ)