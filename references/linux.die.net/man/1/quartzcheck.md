---
title: quartzcheck(1) - Linux man page
source: "https://linux.die.net/man/1/quartzcheck"
---

# quartzcheck(1) - Linux man page

## Name

quartzcheck - Check the consistency of quartz database or table

## Synopsis

**quartzcheck** *<path to btree and prefix>|<quartz directory>* [[ *t* ][ *f* ][ *b* ][ *v* ][ *+* ]]

## Description

quartzcheck - Check the consistency of quartz database or table

### The **btree** (s) is/are always checked - control the output verbosity with:

t = short tree printing
: f = full tree printing b = show bitmap v = show stats about B-tree (default) + = same as tbv e.g. quartzcheck /var/lib/xapian/data/default

quartzcheck /var/lib/xapian/data/default/postlist_ fbv