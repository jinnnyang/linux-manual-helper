---
title: genericseq.pl(1) - Linux man page
source: "https://linux.die.net/man/1/genericseq.pl"
---

# genericseq.pl(1) - Linux man page

## Name

genericseq.pl - generates xml sequence diagrams from various inputs

## Usage

```
genericseq.pl -t 'Title' SeqModule [args_for_SeqModule...]
```

## Description

Currently there are three sequencing modules you can use for SeqModule above. They are

```
UML::Sequence::SimpleSeq
UML::Sequence::PerlSeq
UML::Sequence::JavaSeq
```

See the documentation in these modules for details on their arguments. To write your own sequence helper, see UML::Sequence::SimpleSeq and implement the same API .