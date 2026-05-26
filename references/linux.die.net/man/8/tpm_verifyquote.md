---
title: tpm_verifyquote(8) - Linux man page
source: "https://linux.die.net/man/8/tpm_verifyquote"
---

# tpm_verifyquote(8) - Linux man page

## Name

tpm_verifyquote

## Synopsis

**tpm_verifyquote** [ **-hv** ] PUBKEY-FILE HASH-FILE NONCE-FILE [QUOTE-FILE]

## Description

The program verifies the signature produced by a TPM quote in the file QUOTE-FILE, or when absent, the quote read from standard input. The file PUBKEY-FILE contains the public key used to validate the signature. The file HASH-FILE contains the signed data generated using the same key and Platform Configuration Registers used to generate the quote. Critically, the signed data includes the PCR composite hash used to validate that the PCRs contain their expected values. The file NONCE-FILE contains the nonce used to generate the quote.

-h
: Display command usage info.

-v
: Display command version info.

## See Also

***[tpm_quote_tools](https://linux.die.net/man/8/tpm_quote_tools)** (8)* , ***[tpm_mkaik](https://linux.die.net/man/8/tpm_mkaik)** (8)* , ***[tpm_getpcrhash](https://linux.die.net/man/8/tpm_getpcrhash)** (8)* , ***[tpm_getquote](https://linux.die.net/man/8/tpm_getquote)** (8)*