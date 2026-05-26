---
title: sieve-dump(1) - Linux man page
source: "https://linux.die.net/man/1/sieve-dump"
---

# sieve-dump(1) - Linux man page

## Name

sieve-dump - Pigeonhole's Sieve script binary dump tool

## Synopsis

**sieve-dump** [ *options* ] *sieve-binary* [ *out-file* ]

## Description

The **sieve-dump** command is part of the Pigeonhole Project ( **[pigeonhole](https://linux.die.net/man/7/pigeonhole)** (7)), which adds Sieve (RFC 5228) support to the Dovecot secure IMAP and POP3 server ( **[dovecot](https://linux.die.net/man/1/dovecot)** (1)).

Using the **sieve-dump** command, Sieve binaries, which are produced for instance by **[sievec](https://linux.die.net/man/1/sievec)** (1), can be transformed into a human-readable textual representation. This can provide valuable insight in how the Sieve script is executed. This is also particularly useful to view corrupt binaries that can result from bugs in the Sieve implementation. This tool is intended mainly for development purposes, so normally system administrators and users will not need to use this tool.

The format of the output is not explained here in detail, but it should be relatively easy to understand. The Sieve binaries comprise a set of data blocks, each of which can contain arbitrary data. For the base language implementation two blocks are used: the first containing a specification of all required language extensions and the second containing the main Sieve program. Compiled Sieve programs are represented as flat byte code and therefore the dump of the main program is a disassembly listing of the interpreter operations. Extensions can define new operations and use additional blocks. Therefore, the output of **sieve-dump** depends greatly on the language extensions used when compiling the binary.

## Options

**-c** *config-file*

: Alternative Dovecot configuration file path.

**-h**

Produce per-block hexdump output of the whole binary instead of the normal human-readable output.
**-x** *extensions*
: 
  Set the available extensions. The parameter is a space-separated list of the active extensions. By prepending the extension identifiers with **+** or **-** , extensions can be included or excluded relative to the default set of extensions. If no extensions have a **+** or **-** prefix, only those extensions that are explicitly listed will be enabled. Unknown extensions are ignored and a warning is produced. By default, all supported extensions are available, except for deprecated extensions or those that are still under development.
  
  For example **-x** "+imapflags -enotify" will enable the deprecated imapflags extension along with all extensions that are available by default, except for the enotify extension.

## Arguments

*sieve-binary*

: Specifies the Sieve binary file that needs to be dumped.

*out-file*
: Specifies where the output must be written. This argument is optional. If omitted, the output is written to **stdout** .

## Exit Status

**sieve-dump** will exit with one of the following values:

**0**

Delivery was successful. (EX_OK, EXIT_SUCCES)

**1**

Operation failed. This is returned for almost all failures. (EXIT_FAILURE)

**64**

Invalid parameter given. (EX_USAGE)

## Files

*/usr/local/etc/dovecot/dovecot.conf*

: Dovecot's main configuration file.

*/usr/local/etc/dovecot/conf.d/90-sieve.conf*
: Sieve interpreter settings (included from Dovecot's main configuration file)

## Reporting Bugs

Report bugs, including *doveconf -n* output, to the Dovecot Mailing List <[dovecot@dovecot.org](mailto:dovecot@dovecot.org)>. Information about reporting Dovecot and Pigeonhole bugs is available at: [http://dovecot.org/bugreport.html](http://dovecot.org/bugreport.html)

## See Also

**[dovecot](https://linux.die.net/man/1/dovecot)** (1), **[dovecot-lda](https://linux.die.net/man/1/dovecot-lda)** (1), **[sieve-test](https://linux.die.net/man/1/sieve-test)** (1), **[sievec](https://linux.die.net/man/1/sievec)** (1), **[pigeonhole](https://linux.die.net/man/7/pigeonhole)** (7)