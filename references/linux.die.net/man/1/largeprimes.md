---
title: largeprimes(1) - Linux man page
source: "https://linux.die.net/man/1/largeprimes"
---

# largeprimes(1) - Linux man page

## Name

largeprimes -- generate large, random primes using Crypt::Primes.

## Synopsis

```
largeprimes -bitsize=128 -v
largeprimes -bitsize=512 -v=2
largeprimes -bitsize=512 -v -num=10
largeprimes -bitsize=1024 -generator -v
```

## Description

largeprimes generates a provable prime of specified bitsize and prints it on STDOUT . For more details see *Crypt::Primes* (3) manpage.

## See Also

*Crypt::Primes* (3)

## Author

Vipul Ved Prakash, [mail@vipul.net](mailto:mail@vipul.net)

## License

Artistic.