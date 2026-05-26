---
title: ipsec_secrets(8) - Linux man page
source: "https://linux.die.net/man/8/ipsec_secrets"
---

# ipsec_secrets(8) - Linux man page

## Name

ipsec_secrets - prompt for PIN codes and passphrases

## Synopsis

**ipsec** *secrets*

## Description

*Secrets* is an alias for **ipsec auto --rereadsecrets** and rereads all the secrets in the *ipsec.secrets* file. The user will be prompted for all private RSA keys protected by PIN codes and passphrases.

## See Also

**[ipsec.secrets](https://linux.die.net/man/5/ipsec.secrets)** (5)

## History

Written for Openswan <[http://www.openswan.org](http://www.openswan.org)> by Andreas Steffen.

## Bugs

None