---
title: "sigul_setup_client(1): Set up sigul client - Linux man page"
source: "https://linux.die.net/man/1/sigul_setup_client"
---

# sigul_setup_client(1) - Linux man page

## name

sigul_setup_client - Set up a sigul client

## Synopsis

**sigul_setup_client**

## Description

Sets up a NSS database at **~/.sigul** , which is used by the **sigul** command in its default configuration, using certificates used for Fedora build system access.

The Fedora certificates must already be present in their usual locations.

The command interactively prompts for the necessary passwords.

## Files

**~/.sigul**
: A directory containing the **sigul** database and other configuration.

**~/.fedora-server-ca.cert**
: Fedora CA certificate.

**~/.fedora.cert**
: User's Fedora certificate and private key.

## Authors

Miloslav Trmac <[mitr@redhat.com](mailto:mitr@redhat.com)>

## See Also

***[sigul](https://linux.die.net/man/1/sigul)** (1)*