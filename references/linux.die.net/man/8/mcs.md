---
title: "mcs(8): Multi-Category System - Linux man page"
source: "https://linux.die.net/man/8/mcs"
---

# mcs(8) - Linux man page

## Name

mcs - Multi-Category System

## Description

MCS (Multiple Category System) allows users to label files on their system within administrator defined categories. It then uses SELinux Mandatory Access Control to protect those files. MCS is a discretionary model to allow users to mark their data with additional tags that further restrict access. The only mandatory aspect is authorizing users for categories by defining their clearance in policy. However, MCS is similar to MLS and exercises the same code paths and share the same support infrastructure. They just differ in their specific configuration.

The */etc/selinux/{SELINUXTYPE}/setrans.conf configuration file translates the labels on disk to human* readable form. Administrators can define any labels they want in this file. Certain applications like printing and auditing will use these labels to identify the files. By setting a category on a file you will prevent other applications/services from having access to the files. Examples of file lables would be PatientRecord, CompanyConfidential etc.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1)

## Files

/etc/selinux/{SELINUXTYPE}/setrans.conf

## Referenced By

**[mcstransd](https://linux.die.net/man/8/mcstransd)** (8)