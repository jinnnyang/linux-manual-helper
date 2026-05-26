---
title: euca-describe-availability-zones(1) - Linux man page
source: "https://linux.die.net/man/1/euca-describe-availability-zones"
---

# euca-describe-availability-zones(1) - Linux man page

## Name

euca2ools - Shows information about availability zones.

## Description

Shows information about availability zones.

euca-describe-availability-zones [-a, **--access-key** <access_key> ][-s, **--secretkey** <secret_key> ][--config <config_path>

][--debug][--debugger][-h, **--help][--region**
: <region_name> ][-U, **--url** <url> ][--version ][--euca-auth] [--filter name=value] [ zone ]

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

AVAILABLE FILTERS

message
: Message giving information about the Availability Zone.

region-name
: Region the Availability Zone is in (e.g., useast-1).

state
: State of the Availability Zone

zone-name
: Name of the zone.