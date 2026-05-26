---
title: "mpi_comm_create(3): Creates new communicator - Linux man page"
source: "https://linux.die.net/man/3/mpi_comm_create"
---

# mpi_comm_create(3) - Linux man page

## Name

MPI_Comm_create - Creates a new communicator

## Synopsis

```
#include "mpi.h"
int MPI_Comm_create ( MPI_Comm comm, MPI_Group group, MPI_Comm *comm_out )
```

## Input Parameters

**comm**

- communicator (handle)

**group**

- group, which is a subset of the group of *comm* (handle)

## Output Parameter

**comm_out**

: - new communicator (handle)

## Notes For Fortran

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUk6gl1R69YmIGqmcbpvTlr22Zgq6Syt9KUnr_7gTtF3KXKMAKp6kla9FmgnKzn4SOtxuNO5NaQW0gVOXqc4QzBdp3rpbeGodp3JEysAAhu9LhZ3y1ZNziAdRd7TffQWJfLcoFEerbUPWBs-9YI7Fel5feEOz9pCGrbnnshZSPzI0HiG0buTan48ubZyS29mv1Jy9-JvAe1kteZ9IowyCkG6lKtmN8zTI2vv8cWfqYYXRb6mP8vpqRfDaYv_CV74N_dpbOL5VEBe06aCS-SBQxwvrcE6hsljEv4qypwSyN6d3Hq-rT0fkijcZVi4Rw9qz3ZLz4xV4GDdjMq_FIw0I8AnZYCgtJGMVK4A04Csv9BkyTBPLRkHCBOq64b1xfe7y_ovLDgX4s_hMZOA5N0Yph8iP8DENeicodUvSMZvF3I74w6cow9c1xoeehHbbtRIQ1uKY4l9vt0vUfo28TnDXDLaXZ_Jiuc3UHmWn6bYZAawplavp4kpQTWGVMB4TgIdt3Irs3oQExcVuEAY6QwJxR48DXGWCKCP0c9IcHcwRQH9qnE69o6_bQ_BYWVNG8p4_nn2gOvqU7r1oFgwVXthMkDSdB-u7ry6M6lkaiDQfvibsQINSjm5K69giuMtO_OBkahfutLEUZlEY6ZTTb5PmQx2yt3UkzbZVXGJr_9oAPDk3TbV_AkqESQFyf_mGOuqbzOoeHE7eQAhHLW6uUyELYh54bMH0-tuoGW99RGuYQM1N8929F674Jg3-6wqGMT6YgK4xa65xRZvht2BEiioO1QrBa0Eyq7SxD5pSs5CDjm1Mc4xshtWIaq0XkLLQXWQnNzNi1ww95jah0SeEZ-Tg2rJTdKw21Snda9sBRbHGeD_RLarxjVLbMaB5-mr19WDMuhAITQndrEQN72rBWbCnffw9R79gGEf-BFOBYFIMbc7H6aOH-B2xRhcvcKonkE8vlfs5S8IvggD-9azLG08qRrgjbXyZr0x7G3LMYHO60NNHznlNUeskvKtT--1n74WJkxQL3GpLsxy2HmAZWUaIB1u6ulSelQ8h9BtaMVODdrizT1AQaGd3yeqF9pIRuj5Dg7DuqCfcw1Twnai_0cd1TmHc04_FXjYJDgqMMe4ssxq2bMkkb0PBGuOrkDZ3Il2kPsUxhY0ntemg5hsbBtvdaGVQI5br8xodIQy-p_P0c_lFp_zVKXK1rr4CAPN0Qenn60XJDfCVgG5uKzGdDirVLhATaUCaY9CnhaLbBXNUk7v4HlXQgj8SbUjtHCa8ckVElHUBJkWqA0pkiWRa90p1tXvpW-A9kUtJC9W3-Udvb5nPYM5Vpi2sqvUdx4HBF5ZzYw7N1iK2Aat1EzHANYKfv8Q9b4tYah3nqH0pCxwINDKQy0B3CgqszJh1hEJZdmyhmyw1ivhtUVHkh_-i1vpCuBstgbmKz9MxadX_uHwxZLcOUyvXPJX5oHVznNnVWZBIdn57DYZEIl9ASNAzysjyzhSVnTpbArTpgM7HJCwcj-vjWV57kv3V3Va5x1sRU9sFVJWdFnM92YHttyjM638ibLC6L9GGN0UjXyaZuPDm01NS96Y7LLkMDIOIW8HYiaUv4qC-E7sARX_H_5tLhKUE_14OuK8YBGEaFSxIRCXi2AJSM4G5t8SsSdR_JrnAQfyi04OhiJ75ERNJ_fz5W_H3VhGqTsSXw4ukAvLQMRc8VjlB2-2Arql0JUXU9i4cZqL1HDdTCWPcWAYsee1maOZVYgHA-3Ds-O0WIcd-5sUSNKcUttXHJQyi1jgej5n6heyYN0Xcak7QMf8OQIWBVwxpCy_DDBY9Ga_WwVdkfYWcOOl_3NljGyvoS05h0xyeHWE6BN1fLLffnuoGQrwg8d1XSGr5OffRGm6z3HCib2SEyQ13gvN_RqgqHnxQg5ZuiY2MZ73lBfRyOUdU3xg1XxUlzyECLpRcB0HI7IulCQodyKtKq_oQvlXaFxG2blauqXf0rJh6HDOHFzxMeKE9_hNkHpnkDlYVtw8KFDUQfLCWGyq8N1rKOon2cN6Gu-0XKTO0StRaTey15jrpTs28XC39-4-uxAGj-C-BIY0puNg_lLhG8s1Z1CaAL-SWnhHkGd8koGj-CToEm4adnBgk3o1y4xV7ChxIR6YzkcwPkwORKzoJlOHJEgGfWe4OgM05ZqPlM1psZZNFUZCpz-qsBsgmp4Dg0UoGY6zNUHd_H5bOI0J3FmCDPBRD-znphS_XE6GyAXpz5ZR4228wSfhffnlUz504X0eWSqXAbXFPDKoIxjMTHC_1WaZ3o5_s4es942M250fZv1jpiwZfSGOYWW3W7xVP8NylZDzG1FQJhIFbN5KRnWzYevPrLw3V36gB6pbKkV4DFACsOI7aPI9QRjgaD9Vb6NlaDrdrAEZuaBizmd5T97bJ4DSXJMvfXRj2gq0xdn1SBAywit4P8egs_313aP_g2bxCqD_-TIH0R-k9le182_uxcRM6HY5wcJ4G9NiQbbjI7fzAdj1k27VbUKtCjJHOYgdDKL9vsV_V-KnY9e0p7pEjoEH-IiEHPHTS-kTw4i_fHuQQBjriiSpWBHPM4Ni9-eE-LtYHv6RLxgTHKzRG4DPzE0c-Fy1HF_omZojRf36oqeDamZpAevzoW57FZ4kUUHWfW6-MXAfJe39yw5Wf80zQwTvOXIPpn-mC2QfZzVbpHDW80EfzBwc4gXfNMnyVn7UzEP3-re8wgC5NkiUJqhY8Ln79ssyzKyFDSxjmeGZQOpLc7pqnOvhOmZqyk9SfNn39i9nI7v2Ed8tB8PV238OIhKD-rXeiYZYf101qAiRkjH-J44VvP1nrvpDJHn6_EJk3E5UUxh4oGa5zhVEgoJVzlAaDLfuD_pz_vhR1HyS6t7LQvEafNIbO4&opi=122715837)

All MPI routines in Fortran (except for *MPI_WTIME* and *MPI_WTICK* ) have an additional argument *ierr* at the end of the argument list. *ierr* is an integer and has the same meaning as the return value of the routine in C. In Fortran, MPI routines are subroutines, and are invoked with the *call* statement.

All MPI objects (e.g., *MPI_Datatype* , *MPI_Comm* ) are of type *INTEGER* in Fortran.

## Errors

All MPI routines (except *MPI_Wtime* and *MPI_Wtick* ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with *MPI_Errhandler_set* ; the predefined error handler *MPI_ERRORS_RETURN* may be used to cause error values to be returned. Note that MPI does **not** guarentee that an MPI program can continue past an error.

**MPI_SUCCESS**
: - No error; MPI routine completed successfully.

**MPI_ERR_COMM**
: - Invalid communicator. A common error is to use a null communicator in a call (not even allowed in *MPI_Comm_rank* ).

**MPI_ERR_GROUP**
: - Null group passed to function.

**MPI_ERR_INTERN**
: - This error is returned when some part of the MPICH implementation is unable to acquire memory.

## See Also

MPI_Comm_free

## Location

comm_create.c