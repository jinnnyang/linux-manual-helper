---
title: euca-get-password(1) - Linux man page
source: "https://linux.die.net/man/1/euca-get-password"
---

# euca-get-password(1) - Linux man page

## Name

euca2ools - Retrieves decrypts the administrator password for a Windows instance.

## Description

Retrieves decrypts the administrator password

for a Windows instance.

euca-get-password **-k** , **--priv-launch-key** <privatekey> [-a, **--access-key**

<access_key> ][-s, **--secret-key** <secret_key> ][--config
: <config_path> ][--debug][--debugger][-h, **--help][--region** <region_name> ][-U, **--url** <url> ][--version][--euca-auth] instance_id

REQUIRED PARAMETERS

**-k** ,--priv-launch-key
: The file that contains the private key used to launch the instance.

instance_id
: unique identifier for the Windows instance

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