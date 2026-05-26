---
title: euca-describe-regions(1) - Linux man page
source: "https://linux.die.net/man/1/euca-describe-regions"
---

# euca-describe-regions(1) - Linux man page

## Name

euca2ools - Shows information about regions.

## Description

Shows information about regions.

euca-describe-regions [-a, **--access-key** <access_key> ][-s, **--secret-key**

<secret_key> ][--config <config_path>
: ][--debug][--debugger][-h, **--help][--region** <region_name> ][-U, **--url** <url> ][--version][--euca-auth] [--filter name=value] [ described_region_name ]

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

described_region_name
: name of the region to describe

AVAILABLE FILTERS

endpoint
: Endpoint of the region.

region-name
: Name of the region.