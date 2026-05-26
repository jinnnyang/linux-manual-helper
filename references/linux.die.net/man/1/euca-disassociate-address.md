---
title: euca-disassociate-address(1) - Linux man page
source: "https://linux.die.net/man/1/euca-disassociate-address"
---

# euca-disassociate-address(1) - Linux man page

## Name

euca2ools - Disassociate a public IP address from an instance.

## Description

Disassociate a public IP address from an instance.

euca-disassociate-address [-a, **--access-key** <access_key> ][-s, **--secret-key**

<secret_key> ][--config <config_path>
: ][--debug][--debugger][-h, **--help][--region** <region_name> ][-U, **--url** <url> ][--version][--eucaauth] ip

REQUIRED PARAMETERS

ip
: IP address to disassociate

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