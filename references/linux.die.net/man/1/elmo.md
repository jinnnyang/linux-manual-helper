---
title: "elmo(1): ELectronic Mail Operator - Linux man page"
source: "https://linux.die.net/man/1/elmo"
---

# elmo(1) - Linux man page

## Name

elmo - The ELectronic Mail Operator

## Synopsis

**elmo** [ *options* ] [ *email* ]

## Description

Elmo is a feature-rich console mail client for UN*X power users. It integrates functionality commonly realised by separate pieces of software in other mailers.

Elmo features threading, Bayesian mail filter, colors, MIME (including encoded headers support) maildir and (partial) mbox support.

## Options

**elmo** accepts the following options:

**-h, --help**
: Show summary of options.

**-V, --version**
: Show version of program.

**-F** FILE
: Use alternative elmorc file.

## Environment

These environment variables are used when they are not overriden in configuration file.

EDITOR
: Editor to invoke when composing message.

HOME
: Full path of the user's home directory.

MAIL
: Full path to the user's spool mailbox.

MAILDIR
: Full path to the user's spool mailbox.

## Files

~/.elmorc
: User configuration file.

## Authors

> *rzyjontko* <rzyj % plusnet.pl>  
> *Artur* Skura <artur.skura % javart.com.pl>  
> *Krzysztof* Gibas <sdas % gibas.org>