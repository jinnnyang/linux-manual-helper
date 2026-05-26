---
title: euca-create-volume(1) - Linux man page
source: "https://linux.die.net/man/1/euca-create-volume"
---

# euca-create-volume(1) - Linux man page

## Name

euca2ools - Creates a volume in a specified availability zone.

## Description

Creates a volume in a specified availability zone.

euca-create-volume **-z** , **--zone** <zone> [-A, **--access-key** <access_key> ][-S,

**--secret-key** <secret_key> ][--config <config_path>
: ][--debug][--debugger][-h, **--help][--region** <region_name> ][-U, **--url** <url> ][--version][--euca-auth][-s, **--size** <size> ][--snapshot <snapshot> ]

REQUIRED PARAMETERS

**-z** ,--zone
: availability zone to create the volume in

OPTIONAL PARAMETERS

**-A** ,--access-key
: User's Access Key ID.

**-S** ,--secret-key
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

**-s** ,--size
: size of the volume (in GiB).

**--snapshot**
: snapshot id to create the volume from. Either size or snapshot can be specified (not both).