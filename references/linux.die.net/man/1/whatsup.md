---
title: "whatsup(1): up/down nodes in cluster - Linux man pagetemu"
source: "https://linux.die.net/man/1/whatsup"
---

# whatsup(1) - Linux man page

## Name

whatsup - list up and/or down nodes in a cluster

## Synopsis

**whatsup** [ *OPTION* ]... [ *NODES* ]...

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGemHm3hWHnStLDyzmoMq9U&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSNSzsWOf2CjztyWbjmV-TORhYxm6D0zTd755hbrt18U2rW8qaTXf1pwysHNJGayLvMqobj10TTOIMDkalKgg4QlL-uwA)

**whatsup** lists which nodes are currently up or down in a cluster. It determines which nodes are up or down based on information provided by the ****[nodeupdown](https://linux.die.net/man/3/nodeupdown)** (3)** library. Configuration of backend components or clusterlists for the ****[nodeupdown](https://linux.die.net/man/3/nodeupdown)** (3)** library may be needed. Please see ****[libnodeupdown](https://linux.die.net/man/3/libnodeupdown)** (3).**

**whatsup** will check on the status of every node in the cluster unless specific nodes are listed at the command line. If the first node listed is "-", nodes will be read in from standard input. The nodes can be listed in hostrange format, comma separated lists, or space separated lists. See the section below on HOST RANGES for instructions on how to list hosts in hostrange format. The hostnames listed must be the shortened names of hostnames.

The exit value of **whatsup** depends on the options performed on the command line. If the default --updown option is used, the exit value will be 0 if the command succeeds without error. If the --up option is used and no nodes are specified via the command line or standard input, the exit value will be 0 if all cluster nodes are up. If nodes are specified via the command line or standard input, the exit value wil be 0 if all the specified nodes are up. The behavior is similar for the --down option.

## Options

**-h, --help**

: Print help and exit

**-v, --version**
: Print version and exit

**-o** *STRING* , **--hostname** = *STRING*
: server hostname (default=localhost)

**-p** *INT* , **--port** = *INT*
: server port (default=8649)

**-b, --updown**
: List both up and down nodes (default)

**-u, --up**
: List only up nodes

**-d, --down**
: List only down nodes

**-t, --count**
: List only node counts

**-q, --hostrange**
: List nodes in hostrange format (default)

**-c, --comma**
: List nodes in comma separated list

**-n, --newline**
: List nodes in newline separated list

**-s, --space**
: List nodes in space separated list

**-m, --module**
: Use a specific backend module for up-down calculations.

**-r, --last-up-time**
: Output last known up time of nodes and their current up or down state. This option may not be available on some configurations.

**-l, --log**
: Enter **whatsup** logging mode. **Whatsup** will regularly poll the backend tool to calculate up-down state changes and output them to the appropriate output.

**-f, --log-file**
: Specify the log file **Whatsup** should output logging information to. If not specified, defaults to stdout.

**-e, --log-poll**
: Specify the length in seconds the log mode of **whatsup** should regularly poll. Default is 30 seconds.

**-M, --monitor**
: Monitor up-down state changes through event monitoring.

## Host Ranges

As noted in sections above, **whatsup** accepts ranges of hostnames in the general form: prefix[n-m,l-k,...], where n < m and l < k, etc., as an alternative to explicit lists of hosts. This form should not be confused with regular expression character classes (also denoted by ''[]''). For example, foo[19] does not represent foo1 or foo9, but rather represents a degenerate range: foo19.

This range syntax is meant only as a convenience on clusters with a prefixNN naming convention and specification of ranges should not be considered necessary -- the list foo1,foo9 could be specified as such, or by the range foo[1,9].

Some examples of range usage follow:

List all nodes among foo01,foo02,...,foo05 that are up and down whatsup foo[01-05]

List all nodes among foo7,foo9,foo10 that are up and down whatsup foo[7,9-10]

As a reminder to the reader, some shells will interpret brackets ('[' and ']') for pattern matching. Depending on your shell, it may be necessary to enclose ranged lists within quotes. For example, in tcsh, the above two examples should be executed as:

whatsup "foo[01-05]" whatsup "foo[7,9-10]"

## Examples

List all nodes that are up and down. whatsup

List all nodes that are down whatsup -d

List all nodes among foo[0-20] that are down whatsup -d foo[0-20]

List all nodes that are up and down by their alternate names whatsup -a

List all nodes among foo[5-25] that are up by their alternate names whatsup -u -a foo[5-25]

List all nodes that are up in comma separated lists.

whatsup -u -c
List all nodes that are up among the nodes foo2, foo4, and foo8 whatsup -u foo2,foo4,foo8

Only output the number of nodes that are up and down whatsup -t

Only output the number of up nodes whatsup -u -t

Only output the number of up nodes among foo[5-25] whatsup -u -t foo[5-25]

## Files

/usr/bin/whatsup

## See Also

**[libnodeupdown](https://linux.die.net/man/3/libnodeupdown)** (3), **[nodeupdown.conf](https://linux.die.net/man/5/nodeupdown.conf)** (5)

## Origin

Developed by Albert Chu <[chu11@llnl.gov](mailto:chu11@llnl.gov)> on LLNL's Linux clusters. This software is open source and distributed under the terms of the Gnu GPL.