---
title: "elmoconf.pl(1): config tool for Elmo - Linux man page"
source: "https://linux.die.net/man/1/elmoconf.pl"
---

# elmoconf.pl(1) - Linux man page

## Name

elmoconf.pl - Configuration tool for Elmo.

## Synopsis

**elmoconf.pl** [ *option* ]

## Description

Elmoconf.pl is a simple perl script that provides user a configuration file based on his answers to few basic questions.

## Options

**-g** , **--global** [ -f | --force ] [ file ]
: 
  generate global config in /etc/elmorc. If file is specified, then config will be saved in this one.
  
  If '--force' option is set and file /etc/elmorc.new exists, elmoconf.pl will overwrite it without, any warning.

**-F** , **--file** [ file ]
: save results to file. Default ~/.elmorc.

**-h** , **--help**
: print help

**-M** , **--muttrc** [ file ]
: try to extract some variables from your ~/.muttrc. If file is specified, then try to extract data from this one.

**-p** , **--pop**
: add new pop3 account to config

**-P** , **--pinerc** [ file ]
: try to extract some variables from your ~/.pinerc. If file is specified, then try to extract data from this one.

**-s** , **--smtp**
: add new smtp account to config

**-v** , **--version**
: show version

## Files

~/.elmorc
: User configuration file.

/etc/elmorc
: Global configuration file.

## Author

> *Krzysztof* Gibas <sdas % gibas.org>