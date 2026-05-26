---
title: tpm_loadkey(8) - Linux man page
source: "https://linux.die.net/man/8/tpm_loadkey"
---

# tpm_loadkey(8) - Linux man page

## Name

tpm_loadkey

## Synopsis

**tpm_loadkey** [ **-r HOST** ] [ **-hv** ] BLOB-FILE UUID-FILE

## Description

The program loads the key in BLOB-FILE into persistent storage and registers it using the UUID in UUID-FILE.

-r HOST
: Perform operation on remote HOST.

-h
: Display command usage info.

-v
: Display command version info.

## See Also

***[tpm_quote_tools](https://linux.die.net/man/8/tpm_quote_tools)** (8)* , ***[tpm_mkuuid](https://linux.die.net/man/8/tpm_mkuuid)** (8)* , ***[tpm_mkaik](https://linux.die.net/man/8/tpm_mkaik)** (8)* , ***[tpm_unloadkey](https://linux.die.net/man/8/tpm_unloadkey)** (8)*

## Referenced By

**[tpm_getpcrhash](https://linux.die.net/man/8/tpm_getpcrhash)** (8), **[tpm_getquote](https://linux.die.net/man/8/tpm_getquote)** (8)