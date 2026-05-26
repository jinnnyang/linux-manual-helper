---
title: "check-regexp(1): test regex from - Linux man page"
source: "https://linux.die.net/man/1/check-regexp"
---

# check-regexp(1) - Linux man page

## Name

check-regexp - test regular expressions from the command line

## Synopsis

**check-regexp** *'regular expression' 'string1' 'string2'* ...

## Description

check-regexp (GNU Source-highlight)

You simply pass as the first command line argument the regular expression and then the strings you want to try to match.  
It is crucial, in order to avoid shell substitutions, to enclose both the expression and the strings in single quotes.

The program then prints some information about the possibly successful matching.  
In the output the what[0] part represents the whole match, and the what[i] part represents the i-th marked subexpression that matched.

The program also prints possible prefix and suffix.

## Options

This program follows the usual GNU command line syntax, with long options starting with two dashes ('-'). A summary of options is included below.

**-h** , **--help**
: Print help and exit

**-V** , **--version**
: Print version and exit

## Author

check-regexp was written by Lorenzo Bettini <www.lorenzobettini.it>. This man page was written by Cesare Tirabassi <[norsetto@ubuntu.com](mailto:norsetto@ubuntu.com)>.