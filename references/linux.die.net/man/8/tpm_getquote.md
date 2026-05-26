---
title: tpm_getquote(8) - Linux man page
source: "https://linux.die.net/man/8/tpm_getquote"
---

# tpm_getquote(8) - Linux man page

## Name

tpm_getquote

## Synopsis

**tpm_getquote** [ **-r HOST** ] [ **-p PCR-VALUES-FILE** ] [ **-hv** ] UUID-FILE NONCE-FILE QUOTE-FILE PCRS

## Description

The program returns the signature produced by a TPM quote in the file QUOTE-FILE. PCRS is a sequence of integers that specify the Platform Configuration Registers used to produce the signature. The key used for the operation is the one registered under the UUID in UUID-FILE. The nonce used is taken from the file NONCE-FILE.

-r HOST
: Perform operation on remote HOST.

-p PCR-VALUE-FILE
: Store the current list of PCR values in PCR-VALUE-FILE.

-h
: Display command usage info.

-v
: Display command version info.

## See Also

***[tpm_quote_tools](https://linux.die.net/man/8/tpm_quote_tools)** (8)* , ***[tpm_loadkey](https://linux.die.net/man/8/tpm_loadkey)** (8)* , ***[tpm_getpcrhash](https://linux.die.net/man/8/tpm_getpcrhash)** (8)* , ***[tpm_verifyquote](https://linux.die.net/man/8/tpm_verifyquote)** (8)*

## Referenced By

**[tpm_updatepcrhash](https://linux.die.net/man/8/tpm_updatepcrhash)** (8)