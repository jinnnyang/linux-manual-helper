---
title: usewithtor(1) - Linux man page
source: "https://linux.die.net/man/1/usewithtor"
---

# usewithtor(1) - Linux man page

## Name

**usewithtor** - Shell wrapper to simplify the use of the ***[torsocks](https://linux.die.net/man/8/torsocks)** (8)* library to transparently allow an application to use a SOCKS proxy.

## Synopsis

**usewithtor** [application [application's arguments]]

## Description

**usewithtor** is a wrapper between the torsocks library and the application what you would like to run socksified.

## Options

**[application** [application's arguments]]
: run the application as specified with the environment (LD_PRELOAD) set such that ***[torsocks](https://linux.die.net/man/8/torsocks)** (8)* will transparently proxy SOCKS connections in that program.

## Usewithtor Versus Torsocks

**usewithtor** runs *****[torsocks](https://linux.die.net/man/1/torsocks)** (1)*** with the default configuration file, located at **/etc/torsocks.conf.** Running ***[torsocks](https://linux.die.net/man/1/torsocks)** (1)* directly means that no configuration file will be used (unless you manually set the TORSOCKS_CONF_FILE or TSOCKS_CONF_FILE environment variable), instead *****[torsocks](https://linux.die.net/man/8/torsocks)** (8)*** will use defaults that are sensible for most Tor installations.

## Usewithtor Versus Torify

*****usewithtor** (1)*** and *****[torify](https://linux.die.net/man/1/torify)** (1)*** intend to achieve the same ends for most practical purposes. However *****[torify](https://linux.die.net/man/1/torify)** (1)*** will use a default tsocks installation if one exists. *****Usewithtor** (1)*** will only ever use a *****[torsocks](https://linux.die.net/man/8/torsocks)** (8)*** installation.

## See Also

***[torsocks.conf](https://linux.die.net/man/5/torsocks.conf)** (5) **[torsocks](https://linux.die.net/man/1/torsocks)** (1) **usewithtor** (1)*

## Author

Robert Hogan ([robert@roberthogan.net](mailto:robert@roberthogan.net)).This script is very similar to ***[torify](https://linux.die.net/man/1/torify)** (1)* , provided by the Tor project.