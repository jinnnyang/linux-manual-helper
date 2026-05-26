---
title: mpe_finish_log(4) - Linux man page
source: "https://linux.die.net/man/4/mpe_finish_log"
---

# mpe_finish_log(4) - Linux man page

## Name

MPE_Finish_log - Send log to master, who writes it out

## Synopsis

```
int MPE_Finish_log( filename )
char *filename;
```

## Notes

This routine dumps a logfile in alog or clog format. It is collective over *MPI_COMM_WORLD* . The default is alog format. To generate clog output, set the environment variable MPE_LOG_FORMAT to CLOG.

## Location

mpe_log.c