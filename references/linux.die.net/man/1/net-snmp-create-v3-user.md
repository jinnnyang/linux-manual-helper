---
title: net-snmp-create-v3-user(1) - Linux man page
source: "https://linux.die.net/man/1/net-snmp-create-v3-user"
---

# net-snmp-create-v3-user(1) - Linux man page

## Name

net-snmp-create-v3-user - create a SNMPv3 user in net-snmp configuration file

## Synopsis

**net-snmp-create-v3-user [-ro] [-a authpass] [-x privpass] [-X DES|AES] [username]**

## Description

The *net-snmp-create-v3-user* shell script is designed to create a new user in net-snmp configuration file (/var/net-snmp/snmpd.conf by default).

## Options

**--version**

: displays the net-snmp version number

**-ro**

create an user with read-only permissions
**-a authpass**
: specify authentication password

**-x privpass**
: specify encryption password

**-X DES|AES**
: specify encryption algorithm