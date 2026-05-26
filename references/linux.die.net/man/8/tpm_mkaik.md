---
title: tpm_mkaik(8) - Linux man page
source: "https://linux.die.net/man/8/tpm_mkaik"
---

# tpm_mkaik(8) - Linux man page

## Name

tpm_mkaik

## Synopsis

**tpm_mkaik** [ **-zuhv** ] BLOB-FILE PUBKEY-FILE

## Description

The program generates a TPM Attestation Identity Key and stores it in the file BLOB-FILE. The public key is stored in the file PUBKEY-FILE. The public key is DER encoded.

-z
: Use the well known secret used as the owner secret.

-u
: Use TSS UNICODE encoding for passwords.

-h
: Display command usage info.

-v
: Display command version info.

## Bugs

Sometimes, when **tpm_mkaik** is invoked without the -z option, no password prompt appears. As a work around, use **tpm_changeownerauth** to set the secret to the well known one, generate the key, and then use **tpm_changeownerauth** to set the secret to its original value.

## See Also

***[tpm_quote_tools](https://linux.die.net/man/8/tpm_quote_tools)** (8)* , ***[tpm_changeownerauth](https://linux.die.net/man/8/tpm_changeownerauth)** (8)*

## Referenced By

**[tpm_loadkey](https://linux.die.net/man/8/tpm_loadkey)** (8), **[tpm_updatepcrhash](https://linux.die.net/man/8/tpm_updatepcrhash)** (8), **[tpm_verifyquote](https://linux.die.net/man/8/tpm_verifyquote)** (8)