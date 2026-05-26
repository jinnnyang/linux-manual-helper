---
title: hdf_get_node(3) - Linux man page
source: "https://linux.die.net/man/3/hdf_get_node"
---

# hdf_get_node(3) - Linux man page

## Name

hdf_get_node - Similar to hdf_get_obj except all the nodes are created if the don't exist.

## Synopsis

```
#include <util/neo_hdf.h>

NEOERR * hdf_get_node (HDF *hdf, const char *name, HDF **ret);
```

## Arguments

hdf -> the dataset node to start from  
name -> the name to walk to

## Description

hdf_get_node is similar to hdf_get_obj, except instead of stopping if it can't find a node in the tree, it will create all of the nodes necessary to hand you back the node you ask for. Nodes are created with no value.

## Return Value

ret -> the dataset node you

asked for

## See Also

***[hdf_set_symlink](https://linux.die.net/man/3/hdf_set_symlink)** (3)* , ***[hdf_get_valuef](https://linux.die.net/man/3/hdf_get_valuef)** (3)* , **compareFunc)** (3), ***[hdf_dump_str](https://linux.die.net/man/3/hdf_dump_str)** (3)* , ***[hdf_get_int_value](https://linux.die.net/man/3/hdf_get_int_value)** (3)* , ***[hdf_read_string_ignore](https://linux.die.net/man/3/hdf_read_string_ignore)** (3)* , ***[hdf_copy](https://linux.die.net/man/3/hdf_copy)** (3)* , ***hdf_get_node** (3)* , ***[hdf_set_value](https://linux.die.net/man/3/hdf_set_value)** (3)* , ***[hdf_obj_child](https://linux.die.net/man/3/hdf_obj_child)** (3)* , ***[hdf_read_string](https://linux.die.net/man/3/hdf_read_string)** (3)* , ***[hdf_set_buf](https://linux.die.net/man/3/hdf_set_buf)** (3)* , ***[hdf_register_fileload](https://linux.die.net/man/3/hdf_register_fileload)** (3)* , ***[hdf_get_obj](https://linux.die.net/man/3/hdf_get_obj)** (3)* , ***[hdf_get_attr](https://linux.die.net/man/3/hdf_get_attr)** (3)* , ***[hdf_obj_top](https://linux.die.net/man/3/hdf_obj_top)** (3)* , ***[hdf_dump_format](https://linux.die.net/man/3/hdf_dump_format)** (3)* , ***[hdf_destroy](https://linux.die.net/man/3/hdf_destroy)** (3)* , ***[hdf_init](https://linux.die.net/man/3/hdf_init)** (3)* , ***[hdf_obj_value](https://linux.die.net/man/3/hdf_obj_value)** (3)* , ***[hdf_write_string](https://linux.die.net/man/3/hdf_write_string)** (3)* , ***hdf_set_valuevf** (3)* , ***[hdf_sort_obj](https://linux.die.net/man/3/hdf_sort_obj)** (3)* , ***[hdf_write_file_atomic](https://linux.die.net/man/3/hdf_write_file_atomic)** (3)* , ***[hdf_obj_attr](https://linux.die.net/man/3/hdf_obj_attr)** (3)* , ***[hdf_set_valuef](https://linux.die.net/man/3/hdf_set_valuef)** (3)* , ***[hdf_get_copy](https://linux.die.net/man/3/hdf_get_copy)** (3)* , ***[hdf_write_file](https://linux.die.net/man/3/hdf_write_file)** (3)* , ***[hdf_get_valuevf](https://linux.die.net/man/3/hdf_get_valuevf)** (3)* , ***[hdf_set_int_value](https://linux.die.net/man/3/hdf_set_int_value)** (3)* , ***[hdf_dump](https://linux.die.net/man/3/hdf_dump)** (3)* , ***[hdf_get_value](https://linux.die.net/man/3/hdf_get_value)** (3)* , ***[hdf_set_copy](https://linux.die.net/man/3/hdf_set_copy)** (3)* , ***[hdf_obj_next](https://linux.die.net/man/3/hdf_obj_next)** (3)* , ***[hdf_search_path](https://linux.die.net/man/3/hdf_search_path)** (3)* , ***[hdf_obj_name](https://linux.die.net/man/3/hdf_obj_name)** (3)* , ***[hdf_set_attr](https://linux.die.net/man/3/hdf_set_attr)** (3)* , ***[hdf_get_child](https://linux.die.net/man/3/hdf_get_child)** (3)* , **hdf_remove_tree**

## Referenced By

**[hdf_remove_tree](https://linux.die.net/man/3/hdf_remove_tree)** (3)