---
title: hdf_copy(3) - Linux man page
source: "https://linux.die.net/man/3/hdf_copy"
---

# hdf_copy(3) - Linux man page

## Name

hdf_copy - copy part of an HDF dataset to another

## Synopsis

```
#include <util/neo_hdf.h>

NEOERR* hdf_copy (HDF *dest_hdf, const char *name, HDF *src);
```

## Arguments

dest_hdf -> the destination dataset  
name -> the name of the destination node  
src -> the hdf dataset to copy to the destination

## Description

hdf_copy is a deep copy of an HDF tree pointed to by src to the named node of dest. dest and src need not be part of the same data set

## Return Value

None

## See Also

***[hdf_set_symlink](https://linux.die.net/man/3/hdf_set_symlink)** (3)* , ***[hdf_get_valuef](https://linux.die.net/man/3/hdf_get_valuef)** (3)* , **compareFunc)** (3), ***[hdf_dump_str](https://linux.die.net/man/3/hdf_dump_str)** (3)* , ***[hdf_get_int_value](https://linux.die.net/man/3/hdf_get_int_value)** (3)* , ***[hdf_read_string_ignore](https://linux.die.net/man/3/hdf_read_string_ignore)** (3)* , ***hdf_copy** (3)* , ***[hdf_get_node](https://linux.die.net/man/3/hdf_get_node)** (3)* , ***[hdf_set_value](https://linux.die.net/man/3/hdf_set_value)** (3)* , ***[hdf_obj_child](https://linux.die.net/man/3/hdf_obj_child)** (3)* , ***[hdf_read_string](https://linux.die.net/man/3/hdf_read_string)** (3)* , ***[hdf_set_buf](https://linux.die.net/man/3/hdf_set_buf)** (3)* , ***[hdf_register_fileload](https://linux.die.net/man/3/hdf_register_fileload)** (3)* , ***[hdf_get_obj](https://linux.die.net/man/3/hdf_get_obj)** (3)* , ***[hdf_get_attr](https://linux.die.net/man/3/hdf_get_attr)** (3)* , ***[hdf_obj_top](https://linux.die.net/man/3/hdf_obj_top)** (3)* , ***[hdf_dump_format](https://linux.die.net/man/3/hdf_dump_format)** (3)* , ***[hdf_destroy](https://linux.die.net/man/3/hdf_destroy)** (3)* , ***[hdf_init](https://linux.die.net/man/3/hdf_init)** (3)* , ***[hdf_obj_value](https://linux.die.net/man/3/hdf_obj_value)** (3)* , ***[hdf_write_string](https://linux.die.net/man/3/hdf_write_string)** (3)* , ***hdf_set_valuevf** (3)* , ***[hdf_sort_obj](https://linux.die.net/man/3/hdf_sort_obj)** (3)* , ***[hdf_write_file_atomic](https://linux.die.net/man/3/hdf_write_file_atomic)** (3)* , ***[hdf_obj_attr](https://linux.die.net/man/3/hdf_obj_attr)** (3)* , ***[hdf_set_valuef](https://linux.die.net/man/3/hdf_set_valuef)** (3)* , ***[hdf_get_copy](https://linux.die.net/man/3/hdf_get_copy)** (3)* , ***[hdf_write_file](https://linux.die.net/man/3/hdf_write_file)** (3)* , ***[hdf_get_valuevf](https://linux.die.net/man/3/hdf_get_valuevf)** (3)* , ***[hdf_set_int_value](https://linux.die.net/man/3/hdf_set_int_value)** (3)* , ***[hdf_dump](https://linux.die.net/man/3/hdf_dump)** (3)* , ***[hdf_get_value](https://linux.die.net/man/3/hdf_get_value)** (3)* , ***[hdf_set_copy](https://linux.die.net/man/3/hdf_set_copy)** (3)* , ***[hdf_obj_next](https://linux.die.net/man/3/hdf_obj_next)** (3)* , ***[hdf_search_path](https://linux.die.net/man/3/hdf_search_path)** (3)* , ***[hdf_obj_name](https://linux.die.net/man/3/hdf_obj_name)** (3)* , ***[hdf_set_attr](https://linux.die.net/man/3/hdf_set_attr)** (3)* , ***[hdf_get_child](https://linux.die.net/man/3/hdf_get_child)** (3)* , **hdf_remove_tree**

## Referenced By

**[hdf_remove_tree](https://linux.die.net/man/3/hdf_remove_tree)** (3)