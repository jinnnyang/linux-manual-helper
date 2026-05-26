---
title: "checkmodule(8): SELinux policy module compiler - Linux man page"
source: "https://linux.die.net/man/8/checkmodule"
---

# checkmodule(8) - Linux man page

## Name

checkmodule - SELinux policy module compiler

## Synopsis

**checkmodule** *[-h] [-b] [-m] [-M] [-U handle_unknown ] [-V] [-o output_file] [input_file]*

## Description

This manual page describes the **checkmodule** command.

**checkmodule** is a program that checks and compiles a SELinux security policy module into a binary representation. It can generate either a base policy module (default) or a non-base policy module (-m option); typically, you would build a non-base policy module to add to an existing module store that already has a base module provided by the base policy. Use semodule_package to combine this module with its optional file contexts to create a policy package, and then use semodule to install the module package into the module store and load the resulting policy.

## Options

**-b,--binary**
: Read an existing binary policy module file rather than a source policy module file. This option is a development/debugging aid.

**-h,--help**
: Print usage.

**-m**
: Generate a non-base policy module.

**-M,--mls**
: Enable the MLS/MCS support when checking and compiling the policy module.

**-V,--version**
: Show policy versions created by this program

**-o,--output filename**
: Write a binary policy module file to the specified filename. Otherwise, checkmodule will only check the syntax of the module source file and will not generate a binary module at all.

**-U,--handle-unknown <action>**
: Specify how the kernel should handle unknown classes or permissions (deny, allow or reject).

## Example

```
# Build a MLS/MCS-enabled non-base policy module.
$ checkmodule -M -m httpd.te -o httpd.mod
```

## See Also

*****[semodule](https://linux.die.net/man/8/semodule)** (8)*** **, ***[semodule_package](https://linux.die.net/man/8/semodule_package)** (8)*** SELinux documentation at [http://www.nsa.gov/selinux](http://www.nsa.gov/selinux), especially "Configuring the SELinux Policy".

## Author

This manual page was copied from the checkpolicy man page written by Arpad Magosanyi <[mag@bunuel.tii.matav.hu](mailto:mag@bunuel.tii.matav.hu)>, and edited by Dan Walsh <[dwalsh@redhat.com](mailto:dwalsh@redhat.com)>. The program was written by Stephen Smalley <[sds@epoch.ncsc.mil](mailto:sds@epoch.ncsc.mil)>.

## Referenced By

**[semodule_deps](https://linux.die.net/man/8/semodule_deps)** (8), **[semodule_expand](https://linux.die.net/man/8/semodule_expand)** (8), **[semodule_link](https://linux.die.net/man/8/semodule_link)** (8)