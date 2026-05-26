---
title: splitword(1) - Linux man page
source: "https://linux.die.net/man/1/splitword"
---

# splitword(1) - Linux man page

## Name

splitwd - Collect several text-form dictionary files into a single file to make a <1 line / 1 word type / 1 candidate> format.

## Synopsiss

**splitwd *textjisho* ...**

## Description

If the file in which you registered words consists of several subfiles, it must be converted into a proper format before the word dictionary is created. splitword converts such text-form dictionaries *textjisho* to make a <1 line / 1 word type / 1 candidate> format. The result is output to the standard output.

## Example

```
% splitwd user1.t user2.t | ctow
```

Reads text-form dictionaries user1.t and user2.t, then modifies them into the <1 word type, 1 candidate on 1 line> format. The contents are converted into the Wnn textform dictionary, then output to the standard output.

## See Also

***[ctow](https://linux.die.net/man/1/ctow)** (1)*