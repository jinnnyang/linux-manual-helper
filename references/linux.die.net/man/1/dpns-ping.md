---
title: dpns-ping(1) - Linux man page
source: "https://linux.die.net/man/1/dpns-ping"
---

# dpns-ping(1) - Linux man page

## Name

dpns-ping - check if name server is alive and print its version number

## Synopsis

**dpns-ping** [ **-h** *server* ]

## Description

**dpns-ping** checks if the name server is alive and prints its version number.

## Options

**-h** *server*
: specify the name server hostname. This can also be set thru the DPNS_HOST environment variable.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.