---
title: "cannacheck(1): Japanese input system Canna - Linux man page"
source: "https://linux.die.net/man/1/cannacheck"
---

# cannacheck(1) - Linux man page

## Name

cannacheck - Display information about Japanese input system Canna

## Synopsis

**cannacheck [-v]**

## Description

cannacheck displays the problems concerning use of Canna and the related information. It examines the following items:

-
: Customize file to be used

-
: Romaji-to-Kana conversion dictionary to be used

-
: Destination to which the server is to be connected. Is it connectable?

-
: Dictionaries to be mounted. Are they mountable?

-
: Errors in the customize file

The **problem** (s) are displayed on the standard output if found.

## Options

-v
: Displays all the above information including items that contain no problem.

## Files

/etc/canna/cannahost
: Name of the host under which ***cannaserver** (1M)* is in operation.

## See Also

***cannaserver** (1M)* , ***cannakill** (1M)* , ***[cannastat](https://linux.die.net/man/1/cannastat)** (1)*

## Environment

CANNAHOST
: Specifies the name of the host under which ***cannaserver** (1M)* is in operation.

CANNAFILE
: Specifies the initialize file (.canna).

## Referenced By

**[cannakill](https://linux.die.net/man/1/cannakill)** (1), **[cannaserver](https://linux.die.net/man/1/cannaserver)** (1)