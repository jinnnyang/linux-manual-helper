---
title: mpe_print_datatype_unpack_action(4) - Linux man page
source: "https://linux.die.net/man/4/mpe_print_datatype_unpack_action"
---

# mpe_print_datatype_unpack_action(4) - Linux man page

## Name

MPE_Print_datatype_unpack_action - Prints the operations performed in an unpack of a datatype

## Synopsis

```
int MPE_Print_datatype_unpack_action( fp, count, type, in_offset, out_offset )
FILE         *fp;
int          count;
MPI_Datatype type;
int          in_offset, out_offset;
```

## Input Parameters

**fp**

- FILE pointer for output

**count**

- Count of datatype

**type**

- MPI Datatype
**in_offset,out_offset**
: - offsets for input and output buffer. Should be 0 for most uses.

## Notes

This prints on the selected file the operations that the MPICH implementation will take when unpacking a buffer.

## Location

examine.c