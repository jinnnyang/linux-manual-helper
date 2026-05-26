---
title: pkcs11_startup(1) - Linux man page
source: "https://linux.die.net/man/1/pkcs11_startup"
---

# pkcs11_startup(1) - Linux man page

## Name

pkcs11_startup

## Description

Script that detects available tokens from installed shared object libraries and writes corresponding records to the pk_config_data file. The pkcsslotd daemon later uses this information when initializing the tokens. The script should be run each time a new token has been installed or uninstalled.

## See Also

**[opencryptoki](https://linux.die.net/man/7/opencryptoki)** (7),

**[pkcsslotd](https://linux.die.net/man/8/pkcsslotd)** (8),
**[pk_config_data](https://linux.die.net/man/5/pk_config_data)** (5).