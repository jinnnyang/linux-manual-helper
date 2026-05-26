---
title: cp_result_set_get_headers(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/cp_result_set_get_headers"
---

# cp_result_set_get_headers(3) - Linux man page

## Name

cp_result_set, cp_result_set_is_binary, cp_result_set_get_headers, cp_result_set_get_header, cp_result_set_get_field_types, cp_result_set_get_field_type, cp_result_set_field_count, cp_result_set_row_count, cp_result_set_next, cp_result_set_autodispose cp_result_set_release_row, cp_result_set_destroy - result set functions

## Synopsis

#include <cprops/db.h>

**cp_vector *cp_result_set_next(cp_result_set *** *result_set* **);  
void cp_result_set_autodispose(cp_result_set *** *rs* **, int** *state* **);  
void cp_result_set_release_row(cp_result_set *** *result_set* **,**

**cp_vector *** *row* **);**

**void cp_result_set_destroy(cp_result_set *** *result_set* **);  
int cp_result_set_is_binary(cp_result_set *** *result_set* **);  
cp_vector *cp_result_set_get_headers(cp_result_set *** *result_set* **);  
char *cp_result_set_get_header(cp_result_set *** *result_set* **, int** *column* **);  
cp_vector *cp_result_set_get_field_types(cp_result_set *** *result_set* **);  
cp_field_type cp_result_set_get_field_type(cp_result_set *** *rs* **, int** *col* **);  
int cp_result_set_field_count(cp_result_set *** *result_set* **);  
int cp_result_set_row_count(cp_result_set *** *result_set* **);**

## Description

Once a result set has been obtained from a call to **[cp_db_connection_select](https://linux.die.net/man/3/cp_db_connection_select)** (3) or **[cp_db_connection_execute_statement](https://linux.die.net/man/3/cp_db_connection_execute_statement)** (3), result rows may be retrieved as **[cp_vector](https://linux.die.net/man/3/cp_vector)** (3) structures by calling **cp_result_set_next** . Row vectors represent field content as **[cp_string](https://linux.die.net/man/3/cp_string)** (3) objects if the results are in text format, or for results in binary format, by field type as follows:

: 
  CP_FIELD_TYPE_BOOLEAN -- short
  
  CP_FIELD_TYPE_CHAR -- cp_string
  
  CP_FIELD_TYPE_SHORT -- short
  
  CP_FIELD_TYPE_INT -- int
  
  CP_FIELD_TYPE_LONG -- long
  
  CP_FIELD_TYPE_LONG_LONG -- long long
  
  CP_FIELD_TYPE_FLOAT -- float
  
  CP_FIELD_TYPE_DOUBLE -- double
  
  CP_FIELD_TYPE_VARCHAR -- cp_string
  
  CP_FIELD_TYPE_BLOB -- cp_string
  
  CP_FIELD_TYPE_DATE -- cp_timestampz
  
  CP_FIELD_TYPE_TIME -- cp_timestampz
  
  CP_FIELD_TYPE_TIMESTAMP -- cp_timestampz

**cp_result_set_is_binary** may be called to check what format result rows are in. Result set format depends on the driver implementation for the database being queried. For prepared statements, results may be requested in binary or text format by calling **[cp_db_statement_set_binary](https://linux.die.net/man/3/cp_db_statement_set_binary)** (3), but implementations may or may not respect this setting. It is therefor recommended, if in doubt, to consult **cp_result_set_is_binary** before processing results.

To request the result set to perform memory management, call **cp_result_set_autodispose** with a non-zero *state* value before retrieving result rows. Otherwise result rows should be released by calling **cp_result_set_release_row** .

The result set itself must be released by calling **cp_result_set_destroy** .

**META DATA**

**cp_result_set_get_headers** returns a **cp_vector** containing column titles represented as character pointers. **  
cp_result_set_get_header** is a convenience method for obtaining field title by index. **  
cp_result_set_get_field_types** returns a **cp_vector** containing opinters to **cp_field_type** codes describing the column's content type. **  
cp_result_set_get_field_type** is a convenience method for obtaining field type by index. **  
cp_result_set_field_count** returns the number of columns in the result set. **  
cp_result_set_row_count** returns the number of rows fetched and byffered so far. This number may be less than the total number of rows for the originating query before all results have been fetched. If the read size requested on the connection is not one (1), this number may also be larger than the number of rows returned by **cp_result_set_next** . The number of rows actually fetched from the database may be affected by calling **[cp_db_connection_set_read_result_set_at_once](https://linux.die.net/man/3/cp_db_connection_set_read_result_set_at_once)** (3) and **[cp_db_connection_set_fetch_size](https://linux.die.net/man/3/cp_db_connection_set_fetch_size)** (3) before the call to execute the query.

## Return Value

**cp_result_set_next** returns a **cp_vector** describing the next result row or NULL if no more results are available. **  
cp_result_set_is_binary** returns non-zero if results are in binary format, zero if results are in text format. **  
cp_result_set_get_headers** returns a **cp_vector** containing column titles as character pointers, or NULL if no meta data is available. **  
cp_result_set_get_header** returns the title for the given column index as a character pointer or NULL if no meta data is available. **  
cp_result_set_get_field_types** returns a **cp_vector** containing pointers to **cp_field_type** codes describing column content or NULL if no meta data is available. **  
cp_result_set_get_field_type** returns the field type for the given column index or -1 if no meta data is available. **  
cp_result_set_field_count** returns the number of columns in the result set. **  
cp_result_set_row_count** returns the number of rows read and buffered so far.

## See Also

**[cp_db_connection_set_read_result_set_at_once](https://linux.die.net/man/3/cp_db_connection_set_read_result_set_at_once)** (3), **[cp_db_connection_set_fetch_size](https://linux.die.net/man/3/cp_db_connection_set_fetch_size)** (3), **[cp_db_connection_select](https://linux.die.net/man/3/cp_db_connection_select)** (3), **[cp_db_connection_execute_statement](https://linux.die.net/man/3/cp_db_connection_execute_statement)** (3), **[cp_vector](https://linux.die.net/man/3/cp_vector)** (3), **[cp_string](https://linux.die.net/man/3/cp_string)** (3), **[cp_timestampz](https://linux.die.net/man/3/cp_timestampz)** (3)

## Referenced By

**[cp_dbms](https://linux.die.net/man/3/cp_dbms)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEG3CmnStLcs31SL8xlcuT18&pixel=true) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -31%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -57%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png)