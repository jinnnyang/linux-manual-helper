---
title: xkballocindicatormaps(3) - Linux man page
source: "https://linux.die.net/man/3/xkballocindicatormaps"
---

# xkballocindicatormaps(3) - Linux man page

## Name

XkbAllocIndicatorMaps - Allocates, directly, the *indicators* member of the keyboard description record

## Synopsis

**Status XkbAllocIndicatorMaps (variable_type *** *xkb* **);**

## Arguments

*- xkb*

keyboard description structure

## Description

The *xkb* parameter must point to a valid keyboard description. If it doesn't, *XkbAllocIndicatorMaps* returns a BadMatch error. Otherwise, *XkbAllocIndicatorMaps* allocates and initializes the *indicators* member of the keyboard description record and returns Success. If *XkbAllocIndicatorMaps* was unable to allocate the indicators record, it reports a BadAlloc error.

## RETURN VALUES"

Success

The *XkbAllocIndicatorMaps* function returns Success if it is successful in allocating and initializing the *indicators* member of the keyboard description record.

## Diagnostics

**BadMatch**

A compatible version of Xkb was not available in the server or an argument has correct type and range, but is otherwise invalid

**BadAlloc**

Unable to allocate storage