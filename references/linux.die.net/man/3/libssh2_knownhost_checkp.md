---
title: libssh2_knownhost_checkp(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/libssh2_knownhost_checkp"
---

# libssh2_knownhost_checkp(3) - Linux man page

## Name

libssh2_knownhost_checkp - check a host+key against the list of known hosts

## Synopsis

#include <libssh2.h>

int libssh2_knownhost_checkp(LIBSSH2_KNOWNHOSTS *hosts, const char *host, int port,  
const char *key, size_t keylen,  
int typemask,  
struct libssh2_knownhost **knownhost);

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEOXmS85EnZ_wOIgL4GAFweU&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQy8Y_CHndxc0gwKXpz8RAw8gZVUtHa4jXZY4pHyQ2gT5fiE6gOviUSNNxGjquY1gVyyeHWw-dq9jG6IjzoCTKHBdZUsA) Checks a host and its associated key against the collection of known hosts, and returns info back about the (partially) matched entry.

*host* is a pointer the host name in plain text. The host name can be the IP numerical address of the host or the full name.

*port* is the port number used by the host (or a negative number to check the generic host). If the port number is given, libssh2 will check the key for the specific host + port number combination in addition to the plain host name only check.

*key* is a pointer to the key for the given host.

*keylen* is the total size

in bytes of the key pointed to by the *key* argument

*typemask* is a bitmask that specifies format and info about the data passed to this function. Specificly, it details what format the host name is, what format the key is and what key type it is.

The host name is given as one of the following types: LIBSSH2_KNOWNHOST_TYPE_PLAIN or LIBSSH2_KNOWNHOST_TYPE_CUSTOM.

The key is encoded using one of the following encodings: LIBSSH2_KNOWNHOST_KEYENC_RAW or LIBSSH2_KNOWNHOST_KEYENC_BASE64.

*knownhost* if set to non-NULL, it must be a pointer to a 'struct libssh2_knownhost' pointer that gets filled in to point to info about a known host that matches or partially matches.

## Return Value

***[libssh2_knownhost_check](https://linux.die.net/man/3/libssh2_knownhost_check)** (3)* returns info about how well the provided host + key pair matched one of the entries in the list of known hosts.

LIBSSH2_KNOWNHOST_CHECK_FAILURE - something

prevented the check to be made

LIBSSH2_KNOWNHOST_CHECK_NOTFOUND - no host

match was found

LIBSSH2_KNOWNHOST_CHECK_MATCH - hosts and keys match.

LIBSSH2_KNOWNHOST_CHECK_MISMATCH - host was found, but the keys didn't match!

## Availability

Added in libssh2 1.2.6

## Example

See the ssh2_exec.c example as provided in the tarball.

## See Also

*****[libssh2_knownhost_init](https://linux.die.net/man/3/libssh2_knownhost_init)** (3) **[libssh2_knownhost_free](https://linux.die.net/man/3/libssh2_knownhost_free)** (3) **[libssh2_knownhost_add](https://linux.die.net/man/3/libssh2_knownhost_add)** (3)***