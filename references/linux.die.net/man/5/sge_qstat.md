---
title: sge_qstat(5) - Linux man page
source: "https://linux.die.net/man/5/sge_qstat"
---

# sge_qstat(5) - Linux man page

## Name

sge_qstat - Sun Grid Engine default qstat file format

## Description

*sge_qstat* defines the command line switches that will be used by qstat by default. If available, the default sge_qstat file is read and processed by **[qstat](https://linux.die.net/man/1/qstat)** (1).

There is a cluster global and a user private sge_qstat file. The user private file has the highest precedence and is followed by the cluster global sge_qstat file. Command line switches used with **[qstat](https://linux.die.net/man/1/qstat)** (1) override all switches contained in the user private or cluster global sge_qstat file.

The format of the default files is:

• The default sge_qstat file may contain an arbitrary number of lines. Blank lines and lines with a '#' sign at the first column are skipped. Each line not to be skipped may contain any **[qstat](https://linux.die.net/man/1/qstat)** (1) option as described in the Sun Grid Engine Reference Manual. More than one option per line is allowed.

## Examples

The following is a simple example of a default sge_qstat file:

```
=====================================================
# Just show me my own running and suspended jobs
-s rs -u $user
=====================================================
```

Having defined a default sge_qstat file like this and using qstat as follows:

```
qstat
```

has the same effect as if qstat was executed with:

```
qstat -s rs -u <current_user>
```

## Files

```
<sge_root>/<cell>/common/sge_qstat  global defaults file
 $HOME/.sge_qstat user private defaults file
```

## See Also

**[sge_intro](https://linux.die.net/man/1/sge_intro)** (1), **[qstat](https://linux.die.net/man/1/qstat)** (1), *Sun Grid Engine Installation and Administration Guide*

## Copyright

See **[sge_intro](https://linux.die.net/man/1/sge_intro)** (1) for a full statement of rights and permissions.

## Referenced By

**[qstat-ge](https://linux.die.net/man/1/qstat-ge)** (1)