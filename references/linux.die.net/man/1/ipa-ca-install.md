---
title: "ipa-ca-install(1): Install CA on replica - Linux man page"
source: "https://linux.die.net/man/1/ipa-ca-install"
---

# ipa-ca-install(1) - Linux man page

## Name

ipa-ca-install - Install a CA on a replica

## Synopsis

ipa-ca-install [ *OPTION* ]... replica_file

## Description

Adds a CA as an IPA-managed service. This requires that the IPA server is already installed and configured.

The replica_file is created using the ipa-replica-prepare utility and should be the same one used when originally installing the replica.

## Options

**-d** , **--debug** Enable debug logging when more verbose output is needed

**-p** *DM_PASSWORD* , **--password** = *DM_PASSWORD*
: Directory Manager (existing master) password

**-w** *ADMIN_PASSWORD* , **--admin-password** = *ADMIN_PASSWORD*
: Admin user Kerberos password used for connection check

**--no-host-dns**
: Do not use DNS for hostname lookup during installation

**--skip-conncheck**
: Skip connection check to remote master

**-U** , **--unattended**
: An unattended installation that will never prompt for user input

## Exit Status

0 if the command was successful

1 if an error occurred