---
title: euca-attach-volume(1) - Linux man page
source: "https://linux.die.net/man/1/euca-attach-volume"
---

# euca-attach-volume(1) - Linux man page

## Name

euca2ools - Attaches an EBS volume to an instance.

## Description

Attaches an EBS volume to an instance.

euca-attach-volume **-i** , **--instance** <instance_id> **-d** , **--device** <device> [-a,

**--access-key** <access_key> ][-s, **--secret-key** <secret_key>
: ][--config <config_path> ][--debug][--debugger][-h, **--help][--region** <region_name> ][-U, **--url** <url> ][--version ][--euca-auth] volume_id

REQUIRED PARAMETERS

**-i** ,--instance
: unique id of a running instance to attach the volume to.

**-d** ,--device
: local device name (inside the guest VM) to use.

volume_id
: unique id for the volume to be attached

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