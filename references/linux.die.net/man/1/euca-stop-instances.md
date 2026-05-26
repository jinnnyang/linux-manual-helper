---
title: euca-stop-instances(1) - Linux man page
source: "https://linux.die.net/man/1/euca-stop-instances"
---

# euca-stop-instances(1) - Linux man page

## Name

euca2ools - Stops the specified EBS-based instances.

## Description

Stops the specified EBS-based instances.

euca-stop-instances [-a, **--access-key** <access_key> ][-s, **--secret-key**

<secret_key> ][--config <config_path>
: ][--debug][--debugger][-h, **--help][--region** <region_name> ][-U, **--url** <url> ][--version][--euca-auth][-f, **--force]** instance_id

REQUIRED PARAMETERS

instance_id
: unique identifier for instance to stop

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

**-f** ,--force
: Forces the instance to stop.