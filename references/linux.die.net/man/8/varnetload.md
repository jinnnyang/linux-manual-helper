---
title: varnetload(8) - Linux man page
source: "https://linux.die.net/man/8/varnetload"
---

# varnetload(8) - Linux man page

## Name

varnetload - tool to create reproducable network traffic

## Synopsis

**varnetload** [ *-d delay* ] [ *-t time to run* ] [ *-u url* ]

## Description

**varnetload** is a simple python script to create reproducable sustained network traffic.

In order to use it effectively, you need to have an HTTP server present in your local LAN where you can put files. Upload a large HTML (or any other kind of file) to the HTTP server. Use the -u option of the script to point to that URL. Play with the delay option to vary the load put on your network.

delay
: Sets delay between individual downloads in miliseconds. Default value is 1000. But you my find values range from 0 to 500 more useful.

time to run
: Sets total run time in seconds. Default value is 60.

url
: Sets downloaded resource. Default is http://myhost.mydomain/index.html.

## See Also

***[tuned](https://linux.die.net/man/8/tuned)** (8) **[diskdevstat](https://linux.die.net/man/8/diskdevstat)** (8) **[netdevstat](https://linux.die.net/man/8/netdevstat)** (8) **[scomes](https://linux.die.net/man/8/scomes)** (8)*

## Author

Written by Phil Knirsch <[pknirsch@redhat.com](mailto:pknirsch@redhat.com)>.

## Reporting Bugs

Report bugs to <[pknirsch@redhat.com](mailto:pknirsch@redhat.com)>.