---
title: wnintro(5) - Linux man page
source: "https://linux.die.net/man/5/wnintro"
---

# wnintro(5) - Linux man page

## Name

wnintro - introduction to descriptions of WordNet file formats

## Synopsis

**cntlist** - format of **cntlist** and **cntlist.rev** files

**lexnames** - list of lexicographer file names and numbers

**prologdb** - description of Prolog database files

**senseidx** - format of sense index file

**sensemap** - mapping from senses in WordNet 2.1 to corresponding 3.0 senses

**wndb** - format of WordNet database files

**wninput** - format of WordNet lexicographer files

## Description

This section of the *WordNet Reference Manual* contains manual pages that describe the formats of the various files included in different WordNet 3.0 packages.

## Nomenclature

All files are in ASCII. Fields are generally separated by one space, unless otherwise noted, and each line is terminated with a newline character. In the file format descriptions, terms in *italics* refer to field names. Characters or strings in **boldface** represent an actual character or string as it appears in the file. Items enclosed in italicized square brackets ( *[ ]* ) may not be present. Since several files contain fields that have the identical meaning, field names are consistently defined. For example, several WordNet files contain one or more *synset_offset* fields. In each case, the definition of *synset_offset* is identical.

## See Also

**[wnintro](https://linux.die.net/man/1/wnintro)** (1), **[wnintro](https://linux.die.net/man/3/wnintro)** (3), **[cntlist](https://linux.die.net/man/5/cntlist)** (5), **[lexnames](https://linux.die.net/man/5/lexnames)** (5), **prologdb** (5), **[senseidx](https://linux.die.net/man/5/senseidx)** (5), **sensemap** (5), **[wndb](https://linux.die.net/man/5/wndb)** (5), **[wninput](https://linux.die.net/man/5/wninput)** (5), **[wnintro](https://linux.die.net/man/7/wnintro)** (7), **[wngloss](https://linux.die.net/man/7/wngloss)** (7).

Fellbaum, C. (1998), ed. *"WordNet: An Electronic Lexical Database"* . MIT Press, Cambridge, MA.

## Referenced By

**[binsrch](https://linux.die.net/man/3/binsrch)** (3), **[wnpkgs](https://linux.die.net/man/7/wnpkgs)** (7), **[wnsearch](https://linux.die.net/man/3/wnsearch)** (3), **[wnutil](https://linux.die.net/man/3/wnutil)** (3)