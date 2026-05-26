---
title: mpe_log_comm_send(4) - Linux man page
source: "https://linux.die.net/man/4/mpe_log_comm_send"
---

# mpe_log_comm_send(4) - Linux man page

## Name

MPE_Log_comm_send - Log the send event of a message within a specified MPI_Comm (on the calling thread where the send event takes place).

## Synopsis

```
int MPE_Log_comm_send( MPI_Comm comm, int other_party, int tag, int size )
```

## Input Parameters

**comm**

- MPI_Comm where this process is part of.
**other_party**
: - the rank of the other party, i.e. receive event's rank.

**tag**

- message tag ID.

**size**

- message size in byte.

## Notes

This function is threadsafe.

## Location