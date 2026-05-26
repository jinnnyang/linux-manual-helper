---
title: ipsec_manual(8) - Linux man page
source: "https://linux.die.net/man/8/ipsec_manual"
---

# ipsec_manual(8) - Linux man page

## Name

ipsec_manual - take manually-keyed IPsec connections up and down

## Synopsis

**ipsec** *manual* [--show] [--showonly] [--other] [--iam *address@interface* ] [--config *configfile* ] *operation*

**ipsec** *manual* [ *options* ] --union *operation_part* ...

## Description

This command was obsoleted around the same time that Al Gore invented the internet.

During the jurassic period it was used to manipulates manually-keyed Openswan IPsec connections, setting them up and shutting them down, based on the information in the IPsec configuration file. Normally, manually keyed connections should not be used - automatic keying connections

There are no rational reasons to use this, and it is not supported anymore.

## Referenced By

**[ipsec.conf](https://linux.die.net/man/5/ipsec.conf)** (5), **[ipsec_auto](https://linux.die.net/man/8/ipsec_auto)** (8), **[ipsec_eroute](https://linux.die.net/man/5/ipsec_eroute)** (5), **[ipsec_eroute](https://linux.die.net/man/8/ipsec_eroute)** (8), **[ipsec_ipsec.conf](https://linux.die.net/man/5/ipsec_ipsec.conf)** (5), **[ipsec_ipsec_spi](https://linux.die.net/man/5/ipsec_ipsec_spi)** (5), **[ipsec_ipsec_spi](https://linux.die.net/man/8/ipsec_ipsec_spi)** (8), **[ipsec_klipsdebug](https://linux.die.net/man/5/ipsec_klipsdebug)** (5), **[ipsec_klipsdebug](https://linux.die.net/man/8/ipsec_klipsdebug)** (8), **[ipsec_pf_key](https://linux.die.net/man/5/ipsec_pf_key)** (5), **[ipsec_pf_key](https://linux.die.net/man/8/ipsec_pf_key)** (8), **[ipsec_policy](https://linux.die.net/man/8/ipsec_policy)** (8), **[ipsec_setup](https://linux.die.net/man/8/ipsec_setup)** (8), **[ipsec_showdefaults](https://linux.die.net/man/8/ipsec_showdefaults)** (8), **[ipsec_spi](https://linux.die.net/man/5/ipsec_spi)** (5), **[ipsec_spi](https://linux.die.net/man/8/ipsec_spi)** (8), **[ipsec_spigrp](https://linux.die.net/man/5/ipsec_spigrp)** (5), **[ipsec_spigrp](https://linux.die.net/man/8/ipsec_spigrp)** (8), **[ipsec_tncfg](https://linux.die.net/man/5/ipsec_tncfg)** (5), **[ipsec_tncfg](https://linux.die.net/man/8/ipsec_tncfg)** (8), **[ipsec_version](https://linux.die.net/man/5/ipsec_version)** (5)