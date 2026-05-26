---
title: trace-cmd-extract(1) - Linux man page
source: "https://linux.die.net/man/1/trace-cmd-extract"
---

# trace-cmd-extract(1) - Linux man page

## Name

trace-cmd-extract - extract out the data from the Ftrace Linux tracer.

## Synopsis

**trace-cmd extract [** *OPTIONS* **]**

## Description

The **[trace-cmd](https://linux.die.net/man/1/trace-cmd)** (1) extract is usually used after ***[trace-cmd-start](https://linux.die.net/man/1/trace-cmd-start)** (1)* and ***[trace-cmd-stop](https://linux.die.net/man/1/trace-cmd-stop)** (1)* . It can be used after the Ftrace tracer has been started manually through the Ftrace pseudo file system.

The extract command creates a trace.dat file that can be used by ***[trace-cmd-report](https://linux.die.net/man/1/trace-cmd-report)** (1)* to read from. It reads the kernel internal ring buffer to produce the trace.dat file.

## Options

**-p** *plugin*

: Although **extract** does not start any traces, some of the plugins require just reading the output in ASCII format. These are the latency tracers, since the latency tracers have a separate internal buffer. The plugin option is therefore only necessary for the *wakeup* , *wakeup-rt* , *irqsoff* , *preemptoff* and *preemptirqsoff* plugins.
: 
  ```
  With out this option, the extract command will extract from the internal
  Ftrace buffers.
  ```

**-O** *option*
: If a latency tracer is being extracted, and the **-p** option is used, then there are some Ftrace options that can change the format. This will update those options before extracting. To see the list of options see *trace-cmd-list* . To enable an option, write its name, to disable the option append the characters *no* to it. For example: *noprint-parent* will disable the *print-parent* option that prints the parent function in printing a function event.

**-o** *outputfile*
: By default, the extract command will create a *trace.dat* file. This option will change where the file is written to.

## See Also

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVQn6tZt-875dGC4mUTTaZv_xMLlRlk1t8fzikNl0QjOVRu5RdLYoYQlSZRZDkC5noh7q30oEnyAHGl-MjAS-PEtdg3QQgdxh7uu9OLiYhtKOd2lXXfHz6fsPrDFDe5b7m2VHIqoV5PRtVhpGhqh3rzq6Q5Kxa2nc4gPK5dRmIAXdvx3yppla4U4yk4N4hCjxBYPo66YvSL1VjWBF1ICDy9_UyIYtygVCQZl8yPX1cpHVzmuiuJMsuV8nr960L2Xer5q-OijKyfRNSNkln7bx8be4KMWJaGbes_HOsfDrgv42niFopB3pB7JMGtaDywuF_-fvDPRcTF6QLH84udH1FDc-ZdH-iyDOiKieCm2VbrkcBhSJ5JtO2duy982Wte2GnSeifeyhI5YO3sv0G5r6wGPIvHDXzuCdJKpIwQp0eQ3nm0eMWv2FH-nVthCAKTt9uaq_xLZ494kocjzuGeBND3c3J4EFPITLb8yktB7eTy29cqqM3vPRVJwVIEPkVho4ZyKH5K0uCyhzZDWm_EXzIjN0Qlta0Vdpw23pKZqBsCCIaJv-fCsl2J8aAd6ATW8ZIwFZDWbH7tcMMo8DE5Nsp_FdVR6RY3-6CmyWGlFS2zN80zwpL3o43QUqvCZHM0KpcAIzAcGWGoLtNfLrfVy3HONEgT7W8UbzQbhpHwDPiJL4canW7vOjJxI0SmpjfP-YRBIFCdZ98gAZWoZbln3puFiU1B1EP0w-VQGewLy-tNaON-semikn0IcNB4V30MNzt6OVS91kbvHCdur6ByBRkcFjsEzeQQzwvmuKEjQVXpTxIY_ymEAtJhhu580OnMbvPy5vMGcyg_3PxUwTyXrPEsk1SCJMUAdqfC8v6dQS0sbnYgxn5Xq3iA8JV4mD9mrZQyg5XtH07nhquvsF4ihTmV0ksBj8ZGPb8cjQRzeO8aJQ03KZaUMNCit7JQZhAEJLaJhKiNOXlHdFGGamxZgJ_dbP6iIqNhwPPJpKVvhibIv5Bg5Vnw7l1xNJmMuGDPE4oIUUXw1VGntoVnrfirA5x3WdZva5X3t_MncDw9lQpmpW2KrGHt1EBu_ucK7oLbO2AWf0KVFnLMsB2sec54HotsAJjkjeja6RPdxadvip93uNG0te8r0Bnz6rAEefmjnN71eEq8ndMMm_ODGmRT0-HQGm40DBZWG9LVYHB7HYK9Ms8124xBevsUHPzurvGrpkDRkWwsSkA1tR2iPwVbHPEGvWLMZUKzj87kgTiad0C-TQvHCDPgjN6eAnn7ZCDxh7OkOxsnLk0AjoYVY69Jw4NHGbFMMoUB0n_vmaXnjpwm7VtRHzYzZ8PJTcXaIKKzEk800xFcUp8W2yp0iuE-M_8toQgNs7voLLie9OvGLloVRRniEhpBTiGgslsxuI8bLQha1uK1lgjHNvJQftKI3w6algmvACG3LlP0qFgtp4XB_qwICCfBe7xxXUtFyI-awyTbE5WjdZaKuceMCWyPLIYRSjZmLBA9rGc-5u6b66GDCzzcCD6MXSY36yqv8K61LY8LpGPm9j5WyDXclIKV333Wt98Ye3fONMxZweIDLuPFZOlM_FJQxwcdsOUDpU3CE8v221sOX2hShT1-XLJ4iwBuX4xu3YXql0HdD9wSehC7XcfHZIKml5aEoUPAFLNV_BPb76ogUfUs3bJE-rElGUJ_a1owjkDEtSyt556xfi4hgmdt-SN1Z0jyvRztRkscKH_3_CFs6Ln72mh6JwSQvDI_YJkFI0tJgSxCX4ZwZuej8lU9N9nNyiamCdnm8IQh3mx7szPnZqa7LN6LiyIFD_Th6HOgGiqr2tiH7Ei9PNqd4FV1uwAXlwuRGxFYdctO1NUwSCTSOfa87wrzR_0P_fUEHGLw1_R8emsMgIgrNXjLyg-bzqJKjUWWkSaaxsPJWpgmzAGtT-yg16-tQvrKDPe3njmXAqUNdNH3qJvcaEDl5yHZWkUHS5RvbeXdDR4dVPzdHsLewwc7gc6sZfADDKsIBFK8ry7TvZCS3Lcu7_gmcVYwlwn4Sssw2tXQdSsFE_Rz_U-CFnWIvW15lJuSIYlPcJOhMWec1UpqMyE6ygNbMf3qQYK0CrDY5By9gZA3pQmLgB3az1gj_ytUv8RKQ3_loTqA0Ipki5NRhBnthbfH1UI2yAhDvUtWbX_WevBZet5EfR_UDAGmNYAecoa4hMNUsxsEZeHu5814Pla1AT3_BuKSafbOkMGPZQkp7cmIsmUzqdifcT0Mia0yMS3aGrvPvPY4H2KZKfB5lQ-m_TOUjRp_L4weALo41vq-63HYdniyekBGNweaO7bgR4bU36XNdx-ZGu8R-tH3h8jvUnQ7KhrpTSQtr96ZyhT0J_KTfmQowR_6vELcw0sNUJoIEYixb7OgVR5oM2B_MLgocs_uHRDx520Dd2l9U2MiO83gWA0z-r7zzjvEEgSvkG-zrBrNFLDmBtSUhTPMkCJO67eC35cj0A9NnXU1pFpNQJvmnVivOHRmS7R3n78&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTph7a2ykFWLnwVWUyNBh9sZDtDfdHdbNGentcR3G79TF9mOQkG7nUOzJGHNMlNd1jktqbgjrj6b4Rijf9zN48ZiOeKZw)

**[trace-cmd](https://linux.die.net/man/1/trace-cmd)** (1), **[trace-cmd-record](https://linux.die.net/man/1/trace-cmd-record)** (1), **[trace-cmd-report](https://linux.die.net/man/1/trace-cmd-report)** (1), **[trace-cmd-start](https://linux.die.net/man/1/trace-cmd-start)** (1), **[trace-cmd-stop](https://linux.die.net/man/1/trace-cmd-stop)** (1), **[trace-cmd-reset](https://linux.die.net/man/1/trace-cmd-reset)** (1), **[trace-cmd-split](https://linux.die.net/man/1/trace-cmd-split)** (1), **[trace-cmd-list](https://linux.die.net/man/1/trace-cmd-list)** (1), **[trace-cmd-listen](https://linux.die.net/man/1/trace-cmd-listen)** (1)

## Author

Written by Steven Rostedt, < **[rostedt@goodmis.org](mailto:rostedt@goodmis.org)** [1] >

## Resources

git://git.kernel.org/pub/scm/linux/kernel/git/rostedt/trace-cmd.git

## Copying

Copyright © 2010 Red Hat, Inc. Free use of this software is granted under the terms of the GNU Public License (GPL).

## Notes

1.

[rostedt@goodmis.org](mailto:rostedt@goodmis.org)
: [mailto:rostedt@goodmis.org](mailto:rostedt@goodmis.org)

## Referenced By

**[trace-cmd.dat](https://linux.die.net/man/5/trace-cmd.dat)** (5)