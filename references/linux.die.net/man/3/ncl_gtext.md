---
title: ncl_gtext(3) - Linux man page
source: "https://linux.die.net/man/3/ncl_gtext"
---

# ncl_gtext(3) - Linux man page

## Name

gtext (Text) - The basic output primitive for drawing text. A number of attribute setting routines are available for selecting the size, font, precision, orientation, color, character spacing, etc.

## Synopsis

void gtext(const Gpoint *text_pos, const char *char_string);

## Description

text_pos.x
: (Gfloat, Input) The x world coordinate of the text alignment of the first character in char_string.

text_pos.y
: (Gfloat, Input) The y world coordinate of the text alignment of the first character in char_string.

char_string
: (Input) The characters to be drawn.

## Access

To use the GKS C-binding routines, load the ncarg_gks and ncarg_c libraries.

## See Also

Online: *****gset_text_path** (3NCARG)*** **,** *****gset_text_align** (3NCARG)*** **,** *****gset_text_font_prec** (3NCARG)*** **,** *****gset_char_ht** (3NCARG)*** **,** *****gset_char_space** (3NCARG)*** **,** *****gset_char_up_vec** (3NCARG)*** **,** *****gset_char_expan** (3NCARG)*** **,** *****gset_colr_rep** (3NCARG)*** **,** *****gset_text_colr_ind** (3NCARG)*** **,** *****ginq_text_path** (3NCARG)*** **,** *****ginq_text_align** (3NCARG)*** **,** *****ginq_text_font_prec** (3NCARG)*** **,** *****ginq_char_ht** (3NCARG)*** **,** *****ginq_char_space** (3NCARG)*** **,** *****ginq_char_up_vec** (3NCARG)*** **,** *****ginq_char_expan** (3NCARG)*** **,** *****plotchar** (3NCARG)*** **,** *****gks** (3NCARG)*** **,** *****ncarg_gks_cbind** (3NCARG)***

Hardcopy: User's Guide for NCAR GKS-0A Graphics; NCAR Graphics Fundamentals, UNIX Version

## Copyright

Copyright © 1987-2009  
University Corporation for Atmospheric Research  
The use of this Software is governed by a License Agreement.