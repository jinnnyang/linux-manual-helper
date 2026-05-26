---
title: "bip(1): BIP IRC Proxy - Linux man page"
source: "https://linux.die.net/man/1/bip"
---

# bip(1) - Linux man page

## Name

bip - BIP IRC Proxy

## Synopsis

**bip** [ **-f** *config_file* ] [ **-n** ] [ **-h** ]

## Description

BIP is an IRC Proxy

## Options

**-n**

Don't daemonize. Log into stderr.
**-f** config_file
: Use config_file as the configuration file. If no config file is given, bip will try to open ~/.bip/bip.conf.

**-s** homedir
: Set bip home directory to homedir instead of $HOME/.bip.

**-h**

Help.

## See Also

bip.conf

## Author

Arnaud 'nohar' Cornet Loïc 'Kyoshiro' Gomez

Thanks to jj, YS and lafouine, for hanging around while we were coding.

Crypto shamelessly taken from Christophe 'sexy' Devine.