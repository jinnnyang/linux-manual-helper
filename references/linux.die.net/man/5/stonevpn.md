---
title: "stonevpn.conf(5): config file for OpenVPN - Linux man page"
source: "https://linux.die.net/man/5/stonevpn.conf"
---

# stonevpn.conf(5) - Linux man page

## Name

stonevpn.conf - configuration file for OpenVPN

## Synopsis

**stonevpn.conf**

## Description

*stonevpn.conf* is the configuration file for **StoneVPN** . It follows the rules for **python-configobj**

## Sections

The configuration file has three sections:

**[stonevpn conf]**
: generic configuration for the program, such as the paths to OpenSSL-related files

**[windows conf]**
: configuration template to generate OpenVPN configuration files for Microsoft Windows (TM)

**[unix conf]**
: configuration template to generate OpenVPN configuration files for *nix systems

## Files

/etc/stonevpn.conf

: Configuration file for stonevpn *(1)*

## Author

Léon Keijser <keijser at stone-it dot com>

## See Also

stonevpn *(1)*