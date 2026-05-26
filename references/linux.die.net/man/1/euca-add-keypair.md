---
title: euca-add-keypair(1) - Linux man page
source: "https://linux.die.net/man/1/euca-add-keypair"
---

# euca-add-keypair(1) - Linux man page

## Name

euca-add-keypair - Eucalyptus tool: Creates a new key pair for use with instances.

## Description

Creates a new key pair for use with instances.

euca-add-keypair [-h, **--help]** [--version] [--debug] keypair_name

REQUIRED PARAMETERS

keypair_name - unique name for a keypair to create.

OPTIONAL PARAMETERS

**-a** , **--access-key** User's Access Key ID.

**-s** , **--secret-key** User's Secret Key.

**-U** , **--url** URL of the Cloud to connect to.

**--config** Read credentials and cloud settings from the

specified config file (defaults to $HOME/.eucarc or /etc/euca2ools/eucarc).

**-h** , **--help** Display this help message.

**--version** Display the version of this tool.

**--debug** Turn on debugging.

Euca2ools will use the environment variables EC2_URL, EC2_ACCESS_KEY, EC2_SECRET_KEY, EC2_CERT, EC2_PRIVATE_KEY, S3_URL, EUCALYPTUS_CERT by default.