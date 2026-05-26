---
title: "rand(3): pseudo-random number generator - Linux man page"
source: "https://linux.die.net/man/3/rand"
---

# rand(3) - Linux man page

## Name

rand, rand_r, srand - pseudo-random number generator

## Synopsis

```
#include <stdlib.h>

int rand(void);

int rand_r(unsigned int *  seedp  );

void srand(unsigned int   seed  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**rand_r** (): _POSIX_C_SOURCE >= 1 || _XOPEN_SOURCE || _POSIX_SOURCE

## Description

The **rand** () function returns a pseudo-random integer in the range 0 to **RAND_MAX** inclusive (i.e., the mathematical range [0, **RAND_MAX** ]).

The **srand** () function sets its argument as the seed for a new sequence of pseudo-random integers to be returned by **rand** (). These sequences are repeatable by calling **srand** () with the same seed value.

If no seed value is provided, the **rand** () function is automatically seeded with a value of 1.

The function **rand** () is not reentrant or thread-safe, since it uses hidden state that is modified on each call. This might just be the seed value to be used by the next call, or it might be something more elaborate. In order to get reproducible behavior in a threaded application, this state must be made explicit; this can be done using the reentrant function **rand_r** ().

Like **rand** (), **rand_r** () returns a pseudo-random integer in the range [0, **RAND_MAX** ]. The *seedp* argument is a pointer to an *unsigned int* that is used to store state between calls. If **rand_r** () is called with the same initial value for the integer pointed to by *seedp* , and that value is not modified between calls, then the same pseudo-random sequence will result.

The value pointed to by the *seedp* argument of **rand_r** () provides only a very small amount of state, so this function will be a weak pseudo-random generator. Try **[drand48_r](https://linux.die.net/man/3/drand48_r)** (3) instead.

## Return Value

The **rand** () and **rand_r** () functions return a value between 0 and **RAND_MAX** (inclusive). The **srand** () function returns no value.

## Conforming To

The functions **rand** () and **srand** () conform to SVr4, 4.3BSD, C89, C99, POSIX.1-2001. The function **rand_r** () is from POSIX.1-2001. POSIX.1-2008 marks **rand_r** () as obsolete.

## Notes

The versions of **rand** () and **srand** () in the Linux C Library use the same random number generator as **[random](https://linux.die.net/man/3/random)** (3) and **[srandom](https://linux.die.net/man/3/srandom)** (3), so the lower-order bits should be as random as the higher-order bits. However, on older **rand** () implementations, and on current implementations on different systems, the lower-order bits are much less random than the higher-order bits. Do not use this function in applications intended to be portable when good randomness is needed. (Use **[random](https://linux.die.net/man/3/random)** (3) instead.)

## Example

POSIX.1-2001 gives the following example of an implementation of **rand** () and **srand** (), possibly useful when one needs the same sequence on two different machines.

: 
  ```
  static unsigned long next = 1;
  
  /* RAND_MAX assumed to be 32767 */
  int myrand(void) {
      next = next * 1103515245 + 12345;
      return((unsigned)(next/65536) % 32768);
  }
  
  void mysrand(unsigned seed) {
      next = seed;
  }
  ```

The following program can be used to display the pseudo-random sequence produced by **rand** () when given a particular seed.
: 
  ```
  #include <stdlib.h>
  #include <stdio.h>
  
  int
  main(int argc, char *argv[])
  {
      int j, r, nloops;
      unsigned int seed;
  
     if (argc != 3) {
          fprintf(stderr, "Usage: %s <seed> <nloops>\n", argv[0]);
          exit(EXIT_FAILURE);
      }
  
     seed = atoi(argv[1]);
      nloops = atoi(argv[2]);
  
     srand(seed);
      for (j = 0; j < nloops; j++) {
          r =  rand();
          printf("%d\n", r);
      }
  
     exit(EXIT_SUCCESS);
  }
  ```

## See Also

**[drand48](https://linux.die.net/man/3/drand48)** (3), **[random](https://linux.die.net/man/3/random)** (3)

## Referenced By

**[arc4random](https://linux.die.net/man/3/arc4random)** (3), **[bn](https://linux.die.net/man/3/bn)** (3), **[bn_is_prime](https://linux.die.net/man/3/bn_is_prime)** (3), **[bn_rand](https://linux.die.net/man/3/bn_rand)** (3), **[des](https://linux.die.net/man/3/des)** (3), **[dh](https://linux.die.net/man/3/dh)** (3), **[dh_generate_key](https://linux.die.net/man/3/dh_generate_key)** (3), **[dh_generate_parameters](https://linux.die.net/man/3/dh_generate_parameters)** (3), **[dsa](https://linux.die.net/man/3/dsa)** (3), **[dsa_do_sign](https://linux.die.net/man/3/dsa_do_sign)** (3), **[dsa_generate_key](https://linux.die.net/man/3/dsa_generate_key)** (3), **[dsa_generate_parameters](https://linux.die.net/man/3/dsa_generate_parameters)** (3), **[dsa_sign](https://linux.die.net/man/3/dsa_sign)** (3), **[engine](https://linux.die.net/man/3/engine)** (3), **[evp_bytestokey](https://linux.die.net/man/3/evp_bytestokey)** (3), **[evp_openinit](https://linux.die.net/man/3/evp_openinit)** (3), **[evp_sealinit](https://linux.die.net/man/3/evp_sealinit)** (3), **[generate_randfile](https://linux.die.net/man/1/generate_randfile)** (1), **[genrandom](https://linux.die.net/man/8/genrandom)** (8), **[ksh](https://linux.die.net/man/1/ksh)** (1), **[ksh93](https://linux.die.net/man/1/ksh93)** (1), **[mksh](https://linux.die.net/man/1/mksh)** (1), **[perl561delta](https://linux.die.net/man/1/perl561delta)** (1), **[perl56delta](https://linux.die.net/man/1/perl56delta)** (1), **[rand_add](https://linux.die.net/man/3/rand_add)** (3), **[rand_bytes](https://linux.die.net/man/3/rand_bytes)** (3), **[rand_cleanup](https://linux.die.net/man/3/rand_cleanup)** (3), **[rand_egd](https://linux.die.net/man/3/rand_egd)** (3), **[rand_load_file](https://linux.die.net/man/3/rand_load_file)** (3), **[rand_set_rand_method](https://linux.die.net/man/3/rand_set_rand_method)** (3), **[random_r](https://linux.die.net/man/3/random_r)** (3), **[rsa](https://linux.die.net/man/3/rsa)** (3), **[rsa_blinding_on](https://linux.die.net/man/3/rsa_blinding_on)** (3), **[rsa_generate_key](https://linux.die.net/man/3/rsa_generate_key)** (3), **[rsa_public_encrypt](https://linux.die.net/man/3/rsa_public_encrypt)** (3), **[rsa_sign_asn1_octet_string](https://linux.die.net/man/3/rsa_sign_asn1_octet_string)** (3), **[setstate](https://linux.die.net/man/3/setstate)** (3), **[strfry](https://linux.die.net/man/3/strfry)** (3), **[zshmodules](https://linux.die.net/man/1/zshmodules)** (1)