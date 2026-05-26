---
title: "mpe_seq_end(4): Ends sequential section of code - Linux man page"
source: "https://linux.die.net/man/4/mpe_seq_end"
---

# mpe_seq_end(4) - Linux man page

## Name

MPE_Seq_end - Ends a sequential section of code.

## Synopsis

```
void MPE_Seq_end( MPI_Comm comm, int ng )
```

## Input Parameters

**comm**

- Communicator to sequentialize.

**ng**

- Number in group. This many processes are allowed to execute at the same time. Usually one.

## Notes

See *MPE_Seq_begin* for more details.

## Location

mpe_seq.c