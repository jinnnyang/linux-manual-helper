---
title: dpromdic(1) - Linux man page
source: "https://linux.die.net/man/1/dpromdic"
---

# dpromdic(1) - Linux man page

conversion table into the text-form table **dpromdic** [ *file* ]

## Description

*dpromdic* converts the binary-form Romaji-to-Kana conversion table into the text-form table. It then outputs the result to the standard output.

After a dictionary table is converted into the binary dictionary by using ***[mkromdic](https://linux.die.net/man/1/mkromdic)** (1),* dpromdic can returns it to the text-form table.

The contents converted into binary dictionary from the text dictionary by using ***[mkromdic](https://linux.die.net/man/1/mkromdic)** (1)* is sorted in alphabetical order of Romaji. The comment lines are deleted in this table.

## Exampl

```
% dpromdic test.kp
(The contents of test.kp are output, in text form, to the
standard output.)
% dpromdic test.kp > test1.kpdef
(Dictionary table test1.kpdef is created in text form.)
```

## See Also

**[mkromdic](https://linux.die.net/man/1/mkromdic)** (1)