---
title: tpm_getpcrhash(8) - Linux man page
source: "https://linux.die.net/man/8/tpm_getpcrhash"
---

# tpm_getpcrhash(8) - Linux man page

## Name

tpm_getpcrhash

## Synopsis

**tpm_getpcrhash** [ **-r HOST** ] [ **-hv** ] UUID-FILE HASH-FILE PCR-VALUE-FILE PCRS

## Description

The program returns the signed data produced by a TPM quote in the file HASH-FILE and the list of Platform Configuration Register values in the file PCR-VALUE-FILE. PCRS is a sequence of integers that specify the Platform Configuration Registers used to produce the signed data. The key used for the operation is the one registered under the UUID in UUID-FILE. The nonce used while quoting is unpredictable. The nonce field in the signed data is ignored when using the signed data to verify a quote.

-r HOST
: Perform operation on remote HOST.

-h
: Display command usage info.

-v
: Display command version info.

## See Also

***[tpm_quote_tools](https://linux.die.net/man/8/tpm_quote_tools)** (8)* , ***[tpm_loadkey](https://linux.die.net/man/8/tpm_loadkey)** (8)* , ***[tpm_getquote](https://linux.die.net/man/8/tpm_getquote)** (8)* , ***[tpm_verifyquote](https://linux.die.net/man/8/tpm_verifyquote)** (8)* , ***tpm_updateprchash** (8)*

## Referenced By

**[tpm_updatepcrhash](https://linux.die.net/man/8/tpm_updatepcrhash)** (8)