---
title: "pk_config_data(5): config file for pkcsslotd - Linux man page"
source: "https://linux.die.net/man/5/pk_config_data"
---

# pk_config_data(5) - Linux man page

## Name

pk_config_data - Configuration file for pkcsslotd.

## Description

This file contains records corresponding to available openCryptoki tokens. At startup, the pkcsslotd daemon parses this file to determine which tokens are available for use. The file should not be manually edited and will be overwritten each time pkcs11_startup is run.

## See Also

**[opencryptoki](https://linux.die.net/man/7/opencryptoki)** (7),

**[pkcsslotd](https://linux.die.net/man/8/pkcsslotd)** (8),
**[pkcs11_startup](https://linux.die.net/man/1/pkcs11_startup)** (1).