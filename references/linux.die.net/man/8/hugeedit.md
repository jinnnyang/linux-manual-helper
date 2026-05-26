---
title: hugeedit(8) - Linux man page
source: "https://linux.die.net/man/8/hugeedit"
---

# hugeedit(8) - Linux man page

## Name

hugeedit - Set default policy for backing text and data with hugepages

## Synopsis

**hugeedit binary**  
**hugeedit [options] binary**

## Description

**hugectl** runs processes with a specific policy for backing memory regions with hugepages. Ordinarily when processes are relinked with **libhugetlbfs** using the recommended linking method, either **hugectl** is required on each execution or environment variables must be set for each execution. **hugeedit** can be used to set bits in the ELF header that determine if the text or data segments are backed by default without further intervention.

If no arguments are specified, **hugeedit** will display what the current defaults for each segment in a binary are. The available

options are

**--text**
: Back the text segments of the binary by default.

**--data**
: 
  Back the data segments of the binary by default

**--disable**
: 
  Back all segments
  
  using small pages by default

## See Also

***[oprofile](https://linux.die.net/man/1/oprofile)** (1), **[libhugetlbfs](https://linux.die.net/man/7/libhugetlbfs)** (7), **[hugectl](https://linux.die.net/man/8/hugectl)** (8)*

## Authors

libhugetlbfs was written by various people on the libhugetlbfs-devel mailing list.