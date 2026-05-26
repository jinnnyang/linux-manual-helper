---
title: mip6d(1) - Linux man page
source: "https://linux.die.net/man/1/mip6d"
---

# mip6d(1) - Linux man page

## Name

mip6d - MIPL Mobile IPv6 and NEMO Basic Support protocol implementation

## Synopsis

**mip6d [options]**

## Description

Mobile IPv6 and NEMO Basic Support

implementation

## Options

**-V, --version**
: Display version information and copyright

**-?, -h, --help**
: Display this help text

**-c <file>**
: Read configuration from <file>. If option is not present, default path (/etc/mip6d.conf) is used.

These options override values read from config file:

**-d <number>**
: Set debug level (0-10)

**-C, --correspondent-node**
: Node is CN

**-H, --home-agent**
: Node is HA

**-M, --mobile-node**
: 
  Node
  
  is MN

## Files

/etc/mip6d.conf

## See Also

***[mip6d.conf](https://linux.die.net/man/5/mip6d.conf)** (5)* , ***[mipv6](https://linux.die.net/man/7/mipv6)** (7)* ,

RFC3775: Mobility Support in IPv6,

RFC3776: Using IPsec to Protect Mobile IPv6 Signaling Between Mobile Nodes and Home Agents

RFC3963: Network Mobility (NEMO) Basic Support Protocol