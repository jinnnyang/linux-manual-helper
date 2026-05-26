---
title: mlpack_hmm_loglik(1) - Linux man page
source: "https://linux.die.net/man/1/mlpack_hmm_loglik"
---

# mlpack_hmm_loglik(1) - Linux man page

## Name

**hmm_loglik** - hidden markov model (hmm) sequence log-likelihood

## Synopsis

```
hmm_loglik  [ -h ] [ -v ]  -i   string   -m   string
```

## Description

This utility takes an already-trained HMM ( **--model_file** ) and evaluates the log-likelihood of a given sequence of observations ( **--input_file** ). The computed log-likelihood is given directly to stdout.

## Required Options

**--input_file (-i) [** *string* **]**

: File containing observations,

**--model_file (-m) [** *string* **]**
: File containing HMM (XML).

## Options

**--help (-h)**

: Default help info.

**--info [** *string* **]**
: Get help on a specific module or option. Default value ''.

**--verbose (-v)**
: Display informational messages and the full list of parameters and timers at the end of execution.

## Additional Information

For further information, including relevant papers, citations, and theory, consult the documentation found at [http://www.mlpack.org](http://www.mlpack.org/) or included with your distribution of MLPACK.