---
title: "checkpolicy(8): SELinux policy compiler - Linux man page"
source: "https://linux.die.net/man/8/checkpolicy"
---

# checkpolicy(8) - Linux man page

## Name

checkpolicy - SELinux policy compiler

## Synopsis

**checkpolicy** *[-b] [-d] [-M] [-c policyvers] [-o output_file] [input_file]*

## Description

This manual page describes the **checkpolicy** command.

**checkpolicy** is a program that checks and compiles a SELinux security policy configuration into a binary representation that can be loaded into the kernel. If no input file name is specified, checkpolicy will attempt to read from policy.conf or policy, depending on whether the -b flag is specified.

## Options

**-b,--binary**
: Read an existing binary policy file rather than a source policy.conf file.

**-d,--debug**
: Enter debug mode after loading the policy.

**-M,--mls**
: Enable the MLS policy when checking and compiling the policy.

**-o,--output filename**
: Write a binary policy file to the specified filename.

**-c policyvers**
: Specify the policy version, defaults to the latest.

**-t,--target**
: Specify the target platform (selinux or xen).

**-U,--handle-unknown <action>**
: Specify how the kernel should handle unknown classes or permissions (deny, allow or reject).

**-V,--version**
: Show version information.

**-h,--help**
: Show usage information.

## See Also

SELinux documentation at [http://www.nsa.gov/selinux](http://www.nsa.gov/selinux), especially "Configuring the SELinux Policy".

## Author

This manual page was written by Arpad Magosanyi <[mag@bunuel.tii.matav.hu](mailto:mag@bunuel.tii.matav.hu)>, and edited by Stephen Smalley <[sds@epoch.ncsc.mil](mailto:sds@epoch.ncsc.mil)>. The program was written by Stephen Smalley <[sds@epoch.ncsc.mil](mailto:sds@epoch.ncsc.mil)>.

## Referenced By

**[checkpolicy_selinux](https://linux.die.net/man/8/checkpolicy_selinux)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[setfiles](https://linux.die.net/man/8/setfiles)** (8)