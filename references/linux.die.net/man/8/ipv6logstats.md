---
title: ipv6logstats(8) - Linux man page
source: "https://linux.die.net/man/8/ipv6logstats"
---

# ipv6logstats(8) - Linux man page

## Name

ipv6logstats - Takes *http* log data from stdin and print a table on output

## Syntax

ipv6logstats [logfile]

## Description

Takes *http* log data from stdin and print a table on output

## Options

[-d|--debug <debug value>] : debug value (bitwise like)
[-q|--quiet] : be more quiet
[-u|--unknown] : print unknown IP addresses to stderr
[-c|--colums] : print statistics in colums
[-n|--noheader] : don't print header in colums mode
[-o|--onlyheader] : print only header in colums mode
[-p|--prefix <token>] : print token as prefix

## Authors

Peter Bieringer <[pb@bieringer.de](mailto:pb@bieringer.de)>