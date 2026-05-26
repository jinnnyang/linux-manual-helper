---
title: msguntypot(1) - Linux man page
source: "https://linux.die.net/man/1/msguntypot"
---

# msguntypot(1) - Linux man page

## Name

msguntypot - update PO files when a typo is fixed in POT file

## Synopsis

**msguntypot -o** *old_pot* **-n** *new_pot pofiles* ...

## Description

When you fix a trivial error which surely doesn't affect translations (e.g. a typo) in a POT file, you should unfuzzy the corresponding msgstr in the translated PO files to avoid so extra work to the translators.

This task is difficult and error prone when done manually, and this tool is there to help doing so correctly. You just need to provide the two versions of the POT file: before the edition and after as marked in the above synopsis, and it all becomes automatic.

## How To Use It

In short, when you discover a typo in one of your [english] message, do the following:

- Regenerate your POT and PO files.
: 
  ```
  make -C po/ update-po # for message program translations
  debconf-updatepo      # for debconf translations
  po4a po4a.conf        # for po4a based documentation translations
  ```
  
  or something else, depending on your project's building settings. You know how to make sure your POT an PO files are uptodate, don't you??

- Make a copy of your POT file.
: 
  ```
  cp myfile.pot myfile.pot.orig
  ```

- Make a copy of all your files.
: 
  ```
  mkdir po_fridge; cp *.po po_fridge
  ```

- Fix your typo
: $EDITOR the_file_in_which_there_is_a_typo

- Regenerate your POT and PO files.
: See above.

At this point, the typo fix fuzzied all the translations, and this unfortunate change is the only one between the PO files of your main directory and the one from the fridge. Here is how to solve this.
- Discard fuzzy translation, restore the ones from the fridge.
: 
  ```
  cp po_fridge/*.po .
  ```

- Manually merge the PO files with the new POT file, but taking the useless fuzzy into account
: 
  ```
  msguntypot -o myfile.pot.orig -n myfile.pot *.po
  ```

- Cleanups.
: 
  ```
  rm -rf myfile.pot.orig po_fridge
  ```

You're done. The typo was eradicated from msgstr of both your POT and PO files, and the PO files were not fuzzyied in the process. Your translators love you already.

## See Also

Despite its name, this tool is not part of the gettext tool suite. It is instead part of po4a. More precisely, it's a random Perl script using the fine po4a modules. For more information about po4a, please see:

**[po4a](https://linux.die.net/man/7/po4a)** (7).

## Authors

```
Martin Quinson (mquinson#debian,org)
```

## Copyright And License

Copyright 2005 by SPI , inc.

This program is free software; you may redistribute it and/or modify it under the terms of GPL (see the COPYING file).

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUxA5a7f9cRxFt-e1tRo46nPeDS3m0PcUsydDI1jJWwvCqpBOZcNYGtlvDhpy3rU3xvUikUYPZMp_ePPrt-mefh5uJdK6Io-LoNyyBuGPH_65TFSZmPYiNmiiXyH_Y-oRywQG0mMEJhmQqzR_WcacVKfJQOwsx1BCMyjJqcGqVNMlgUH0DFp3zyT16RLYTYlmJuA35a56cPOAp2NqSLhh9DDjsnkm_VPsEA045mPxoPv1wjLao51luZAouS7wpQesacA5pxpQ6CURRtUMjzQweKVltATdH9TE9MESZSzGGIQAnD1053qNdpPkSmEMU2WR49Qj7gK1cXIjUyns5dDTAZyFfyqWgi3vjzRI3DVVQm46mq63FfEHiW6fg-xhdIq4eYVAxzqrXzDgUAGlWUKh2RzI-DkaZM1lM5-GyU5gSJPxF8hPSOcJUq_xoDP50tvzOz-r4mUAOFgR5ZB_97C2_PLs8wDFKcfoJV2R5nh2dg2tIUa7Z_hg3_CcxoeVqEqC02E5XkVfzrPz1g7stycpKB5DITNkTnqin_n14hwBxZEsqEfGtWDLHIW40qpyx3a5nABRESnKQFNoxhGXnenW1pAx2sbf0pAYSReno9kv12F_Y923LdVH82HRRXBkpeu6qIAJ3qTwVJ-vZSEawQZu6YsZAePC-kbwDHBGN3GKSYinm5FwkSeurQ45MVyciBxPA4Q2aZyv9fqVfwSi4p1XegL-HnCs3_WX04lwz5OagyXNdBd-PUnf9f7CXxRDKMw7-jVX4N-Bhtm7N4tY9hWntmkBXYihK2mozLFXk252a5YQtiyAvLpgib_06lkFdniumBgV2_HUm0VkdpfG73rRFTJ-skgbw47GtK8ZkJn5WOkrSMdSeo2YRIyQWiB4ssAhri9GoGF_YR7nVDwLsYCyXKAOos3SJPOz9VyiqAlEOvhUE1rT3TcOurh140l-XMcJZShoLLiVGQJTAVM1gmMQ9N0kvr894tvVLXwtpkdZlNHhI9SPpUwRwJg7WGF6akUuZiuuxQ0CSdOktNJyjrpNL3_6KOSQNU_M4sINqxWvvdSnaZ5xbR-HnEMv5On3QJp7RieZ_RBI2wfnQ1imfRUWyA-WL4QqEmJ55bXbW-6JKocuTMBk-RYDgwdsWXkcRACUuveqjh4aADBWhQvrWKS53OdPCp_9TtGu4gSTSktz_fjD4f6Uti-Kb1mPx2b7KOw6kg1lOP6j1e4V_Miqjn0kX19uMbzKS9rnSd58b4AdPPgBxXgCbMPkp-ImLFq11cyPyZZ_cEAe8mmilNSG_n0n5LsCtzOZwiq4webzNtj8p1jk9YqF8NRWQ4B9SlYpsl8JBKAiWSjmkj8FlLjXbf_6YyDC5jntfctV3yeER8rYXDrh9k8vsf6DhvXYgiy0YW1HJe9B_boVfl0MigPEDwP6_O8B3_FOh1qfdmnOg92OkS5ubNPjLMGiRTWq4-Zd6oywfKqvTtTO8l__EgdtAcxNLZCNA4XzoT2fim7g_cT3VsUsgay8LjyVTOA7HZXFKJ5PX6WOm8PaIF_yJHYqL-AztSuSs-HAMbFiN9L4C0oRr4JRWs7119v2xfn9gz6O2SyOnf79ZkpajxOrBJSmtUVX8JHVHhLS2nLqErplFUkPMVf1T8gIVjDwaMC9xh3qSYvEoxN8iR4crYr2iQY7UBHhqNqj7narmoFZ3jlY6SV-UAco4Vumgz5a8Njzd0Sx6tQs5FWLRbIhNeGHBlx_DorCTS9y1ePbmWgaBOdFsLuRbQz_FuKFya8w1j07GpSNrpZxSyONa9MNL253Q-X4VWucolNtmeGmpYemyy9Dy8NRyAGaDfDvCvbL-voHhPKoZT7zwpdGT4Y-MsCcD6l_mcFoWxC9mhTJQLnZxnESvzIKxBY2CCRhAedpCIXWXyr_jYPmkB0LEz2EKjjOrtFGMlQEw_KWvgfRxRSfVlFpC8juzeESh2qXsVxucyW-3qYbHzv9MZdz7S9KiBq-l0Xpf7XNX-0Dqj6CHW28Qq28v3N7nur3CTgWcwodujiwKvmnkDV__vQis2zpePJFhJeHV4QL4WpTn4wyXPda-0qGsw94nY8h5deenaF4yem-d8ibX5CujZpBmhpd_80FuuxocWr2Pnmqt7cVfQTparSIKgtPOI_W_plST2YT9qu-aPqHVHMZ3A6vot9ENQ6X2J4r7-CkoqSH7pfoJeIVvC2rdk3ampuDdU_J1hthxG5tAJvhjbyvuQURHBvfh8jjIUkPp0uNJ4gvPnLOUYWwZEML1JFDNG1D8yJQqko_2QSbN6_EWO_acsHyFdDuALfZl95JDyQkAO7_NhSDwKZ6EmP3vpTbSjtgiGpgkDkhpmNCB3JHQTYelgvOkGpbH0eweXG307Siv8TchrlQ9ZiN9VNbMy63gVbLb6Jc4XaSnOGZk4PKrYUGAIMmBGHq8mdmC1m5J850NUGFxCUeMie5w5WnzZz5H1vPcR1SB-LfL-34wagtijltBC_YizuNg5K7cGFfczfOxg5AiVsnvAg7mfeyagrbXzec6cPeMifd6-nEQoYeDrAZo1gRvmdIs9QsWGX-Y5TW6mgyGR3-3xyg2fWDftCJ_iW9QmP3UK3ib9WcD0Ba4lYo2suA&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR8qWrzt6-aJjTz5fqCOJz8U6KJ3w5r8knkJkG9NkE0-3SPZnB0U7UbHDudCxLJhV7lZEyopMicU5o69mdexYW3Yf08pA)