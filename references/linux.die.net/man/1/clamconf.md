---
title: "clamconf(1): Clam AntiVirus config utility - Linux man page"
source: "https://linux.die.net/man/1/clamconf"
---

# clamconf(1) - Linux man page

## Name

clamconf - Clam AntiVirus configuration utility

## Synopsis

clamconf [options]

## Description

clamconf displays the values of configuration options.

## Options

**-h, --help**
: Display help and exit.

**-V, --version**
: Display software version and exit.

**-c DIR, --config-dir DIR**
: Search for configuration files clamd.conf and freshclam.conf in DIR.

**-n, --non-default**
: Only print non-default settings.

**-g CONFIG_NAME, --generate-config=CONFIG_NAME**
: Generate example configuration file.

## Credits

The idea of this tool is based on Postfix's postconf. clamconf was created under pressure from Tomasz Papszun ;-)

## Author

Tomasz Kojm <[tkojm@clamav.net](mailto:tkojm@clamav.net)>

## See Also

***[clamd.conf](https://linux.die.net/man/5/clamd.conf)** (5)* , ***[freshclam.conf](https://linux.die.net/man/5/freshclam.conf)** (5)*