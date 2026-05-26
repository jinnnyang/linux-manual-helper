---
title: "ccom(1): C compiler - Linux man page"
source: "https://linux.die.net/man/1/ccom"
---

# ccom(1) - Linux man page

## Name

**ccom** - C compiler

## Synopsis

**ccom** [ **-gkpsv** ] [ **-f** *features* ] [ **-m** *options* ] [ **-W** *warnings* ] [ **-X** *flags* ] [ **-x** *settings* ] [ **-Z** *flags* ] [infile] [outfile]

## Description

The **ccom** utility provides a C compiler. The frontend is usually **[pcc](https://linux.die.net/man/1/pcc)** (1). It is *not* intended to be run directly. **ccom** reads the C source from *infile* or standard input and writes the assembler source to *outfile* or to standard output.

The options are as follows:

```
-f   feature
```

: 
  Enable language features. Multiple **-f** options can be given, the following features are supported:
  
  **stack-protector**  
  Enable stack smashing protection. Currently the same as **stack-protector-all** .
  
  **stack-protector-all**  
  Enable stack smashing protection for all functions.
  
  **pack-struct** [  
  = *n* ]  
  Specify maximum alignment for structure members, similar to a #pragma pack statement at the start of the file. If no value is given, the default is 1.
  
  **freestanding**  
  Emit code for a freestanding environment. Currently not implemented.
  
  **-g** ' Include debugging information in the output code for use by symbolic and source-level debuggers. Currently this uses the **stabs** format, encoding information in *s* ymbol *tab* le entrie *s.*
  
  **-k** ' Generate PIC code.
  
  **-m** *option*  
  Target-specific options, used in machine-dependent code. Multiple **-m** options can be given, the following options are supported:
  
  AMD64'
  
  ARM' **little-endian** , **big-endian** , **fpe=fpa** , **fpe=vpf** , **soft-float** , **arch=armv1** , **arch=armv2** , **arch=armv2a** , **arch=armv3** , **arch=armv4** , **arch=armv4t** , **arch=armv4tej** , **arch=armv5** , **arch=armv5te** , **arch=armv5tej** , **arch=armv6** , **arch=armv6t2** , **arch=armv6kz** , **arch=armv6k** & **arch=armv7** .
  
  HPPA'
  
  i386'
  
  M16C'
  
  MIPS' **little-endian** & **big-endian** .
  
  NOVA'
  
  PDP-10
  
  PDP-11
  
  PowerPC **  
  little-endian** , **big-endian** , **soft-float** & **hard-float** .
  
  Sparc64
  
  VAX'
  
  **-p** ' Generate profiling code.
  
  **-s** ' Print statistics to standard error when complete. This includes: name table entries, name string size, permanent allocated memory, temporary allocated memory, lost memory, argument list unions, dimension/function unions, struct/union/enum blocks, inline node count, inline control blocks, and permanent symtab entries.
  
  **-v** ' Display version.
  
  **-W** *warning*  
  Do some basic checks and emit warnings about possible coding problems. Multiple **-W** options can be given, the following warnings are supported:
  
  **error** [  
  = *warning* ]  
  Enable *warning* , and treat it as an error condition. If a specific warning is not given, producing any warning will cause an error.
  
  **implicit-function-declaration**  
  (TODO) Require explicit prototypes for all called functions.
  
  **implicit-int**  
  (TODO) Warn when a function declaration lacks a type.
  
  **missing-prototypes**  
  Require explicit prototypes for all global function definitions.
  
  **pointer-sign**  
  Warn when pointer operations are done with mismatched signed and unsigned values.
  
  **sign-compare**  
  (TODO) Warn about comparisons between signed and unsigned values.
  
  **strict-prototypes**  
  (TODO) Require that function prototypes are strictly C99.
  
  **shadow**  
  Report when a local variable shadows something from a higher scope.
  
  **truncate**  
  Report when integer values may be implicitly truncated to fit a smaller type.
  
  **unknown-pragmas**  
  Report unhandled pragma statements.
  
  **unreachable-code**  
  Report statements that cannot be executed.
  
  Any of the above may be prefixed with ''no-'' in order to disable the effect.
  
  **-X** *flags*  
  C specific debugging where *flags* is one or more of the following:
  
  **b** ' Building of parse trees **  
  d** ' Declarations (using multiple **d** flags gives more output) **  
  e** ' Pass1 trees at exit **  
  i** ' Initializations **  
  n** ' Memory allocations **  
  o** ' Turn off optimisations **  
  p** ' Prototypes **  
  s** ' Inlining **  
  t** ' Type conversions **  
  x** ' Target-specific flag, used in machine-dependent code
  
  **-x** *setting*  
  Enable *setting* in the compiler. Multiple **-x** options can be given, the following settings are supported:
  
  **ccp** ' Apply sparse conditional constant propagation techniques for optimization. Currently not implemented.
  
  **dce** ' Do dead code elimination.
  
  **deljumps**  
  Delete redundant jumps and dead code.
  
  **gnu89**
  
  **gnu99**  
  Use gcc semantics rather than C99 for some things. Currently only inline.
  
  **inline**  
  Replace calls to functions marked with an inline specifier with a copy of the actual function.
  
  **ssa** ' Convert statements into static single assignment form for optimization. Not yet finished.
  
  **tailcall**  
  Enable optimization of tail-recursion functions. Currently not implemented.
  
  **temps**  
  Locate automatic variables into registers where possible, for further optimization by the register allocator.
  
  **uchar**  
  Treat character constants as unsigned values.
  
  **-Z** *flags*  
  Code generator (pass2) specific debugging where *flags* is one or more of the following:
  
  **b** ' Basic block and SSA building **  
  c** ' Code printout **  
  e** ' Trees when entering pass2 **  
  f** ' Instruction matcher, may provide much output **  
  n** ' Memory allocation **  
  o** ' Instruction generator **  
  r** ' Register allocator **  
  s** ' Shape matching in instruction generator **  
  t** ' Type matching in instruction generator **  
  u** ' Sethi-Ullman computations **  
  x** ' Target-specific flag, used in machine-dependent code
  
  ## See Also

**[as](https://linux.die.net/man/1/as)** (1), **[cpp](https://linux.die.net/man/1/cpp)** (1), **[pcc](https://linux.die.net/man/1/pcc)** (1)

## History

The **ccom** compiler is based on the original Portable C Compiler by S. C. Johnson, written in the late 70's. Even though much of the compiler has been rewritten (about 50% of the frontend code and 80% of the backend), some of the basics still remain. Most is written by Anders Magnusson, with the exception of the data-flow analysis part and the SSA conversion code which is written by Peter A Jonsson, and the Mips port that were written as part of a project by undergraduate students at Lulea University of Technology.

This product includes software developed or owned by Caldera International, Inc.

BSD November 14, 2011 BSD

## Referenced By

**[pcc-cpp](https://linux.die.net/man/1/pcc-cpp)** (1)