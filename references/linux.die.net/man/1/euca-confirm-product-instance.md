---
title: euca-confirm-product-instance(1) - Linux man page
source: "https://linux.die.net/man/1/euca-confirm-product-instance"
---

# euca-confirm-product-instance(1) - Linux man page

## Name

euca2ools - Confirm if instance is running with product code attached.

## Description

Confirm if instance is running with product code attached.

euca-confirm-product-instance **-i** , **--instance** <instance_id> [-a, **--access-key**

<access_key> ][-s, **--secret-key** <secret_key>
: ][--config <config_path> ][--debug][--debugger][-h, **--help][--region** <region_name> ][-U, **--url** <url> ][--version ][--euca-auth] product_code

REQUIRED PARAMETERS

**-i** ,--instance
: Unique identifier for a running instance

product_code
: The product code to verify

OPTIONAL PARAMETERS

**-a** ,--access-key
: User's Access Key ID.

**-s** ,--secret-key
: User's Secret Key.

**--config**
: Read credentials and cloud settings from the specified config file (defaults to $HOME/.eucarc or /etc/euca2ools/eucarc).

**--debug**
: Turn on debugging output.

**--debugger**
: Enable interactive debugger on error

**-h** ,--help
: Display this help message.

**--region**
: region to direct requests to

**-U** ,--url
: URL of the Cloud to connect to.

**--version**
: Display the version of this tool.

**--euca-auth**
: Use NC authentication mode