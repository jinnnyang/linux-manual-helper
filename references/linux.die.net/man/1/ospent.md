---
title: ospent(1) - Linux man page
source: "https://linux.die.net/man/1/ospent"
---

# ospent(1) - Linux man page

## Name

ospent - Concatenates entities in an SGML/XML document

## Synopsis

**ospent** [ **-ChnrRv** ] [ **-b** *bctf* ] [ **-c** *sysid* ] [ **-f** *file* ] [ **-D** *directory* ] [ *sysid* ...]

## Description

**ospent** (OpenSP print entity) prints the concatenation of the entities with system identifiers

on the standard output.
The following options are available:

**-b** *bctf* , **--bctf=** *bctf*
: Use the BCTF with name *bctf* for output.

**-c** *sysid* , **--catalog=** *sysid*
: Map public identifiers and entity names to system identifiers using the catalog entry file whose system identifier is *sysid* .

**-C** , **--catalogs**
: This has the same effect as in ****[onsgmls](https://linux.die.net/man/1/onsgmls)** (1)** .

**-D** *directory* , **--directory=** *directory*
: Search directory for files specified in system identifiers. This has the same effect as in ****[onsgmls](https://linux.die.net/man/1/onsgmls)** (1)** .

**-f** *file* , **--error-file=** *file*
: Redirect error messages to *file* .

**-h** , **--help**
: Display a help text and exit.

**-n** , **--non-sgml**
: The entity is a non-SGML data entity. This option forces the octets in the storage objects comprising the entity to be copied exactly without any of the conversions that are done for text entities. Implies **-r** .

**-r** , **--raw**
: Raw output. Don't perform any conversion on RSs and REs when printing the entity. The entity would typically have the storage manager attribute records=asis.

**-R** , **--restricted**
: This has the same effect as in ****[onsgmls](https://linux.die.net/man/1/onsgmls)** (1)** .

**-v** , **--version**
: Print the version number.

## See Also

****[onsgmls](https://linux.die.net/man/1/onsgmls)** (1)** , ****[ospam](https://linux.die.net/man/1/ospam)** (1)** , ****onsgmlnorm** (1)** , ****[osx](https://linux.die.net/man/1/osx)** (1)**

## Authors

**James Clark**

: Author.

**Ian Castle** <[ian.castle@openjade.org](mailto:ian.castle@openjade.org)>
: Author.

## Copyright

## Referenced By

**[nsgmls](https://linux.die.net/man/1/nsgmls)** (1), **[ospcat](https://linux.die.net/man/1/ospcat)** (1), **[sgmlnorm](https://linux.die.net/man/1/sgmlnorm)** (1)