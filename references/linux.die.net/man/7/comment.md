---
title: "comment(7): define/change comment of object - Linux man page"
source: "https://linux.die.net/man/7/comment"
---

# comment(7) - Linux man page

## Name

COMMENT - define or change the comment of an object

## Synopsis

```
COMMENT ON
{
  TABLE  object_name  |
  COLUMN  table_name . column_name  |
  AGGREGATE  agg_name  ( agg_type  [, ...] ) |
  CAST ( sourcetype  AS  targettype ) |
  CONSTRAINT  constraint_name  ON  table_name  |
  CONVERSION  object_name  |
  DATABASE  object_name  |
  DOMAIN  object_name  |
  FUNCTION  func_name  ( [ [  argmode  ] [  argname  ]  argtype  [, ...] ] ) |
  INDEX  object_name  |
  LARGE OBJECT  large_object_oid  |
  OPERATOR  op  ( leftoperand_type ,  rightoperand_type ) |
  OPERATOR CLASS  object_name  USING  index_method  |
  OPERATOR FAMILY  object_name  USING  index_method  |
  [ PROCEDURAL ] LANGUAGE  object_name  |
  ROLE  object_name  |
  RULE  rule_name  ON  table_name  |
  SCHEMA  object_name  |
  SEQUENCE  object_name  |
  TABLESPACE  object_name  |
  TEXT SEARCH CONFIGURATION  object_name  |
  TEXT SEARCH DICTIONARY  object_name  |
  TEXT SEARCH PARSER  object_name  |
  TEXT SEARCH TEMPLATE  object_name  |
  TRIGGER  trigger_name  ON  table_name  |
  TYPE  object_name  |
  VIEW  object_name
 } IS  'text'
```

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWhOcE0m4rsKeFivei_BBECvSa6SkdA5InjV8n5OiWedgmr7PnWuB-J2Rxx4zna2D-v0jBa3Diw7TXV0FnmIcwpCbtxW8m1wcEy9V6OTAl9HhSdVBvmJhT5cYG2fEpt5ZQ_5b1SLS_G19njUG5CNGyaVVAc7OdqnvgVdLtsIf8QgybfLJFc2boKwinSy8QDW2K9qNwdGfVHbEFEysTmMWHOiDSa7rAXvKiFXdNx-iktyWge_to-z9-iarNVC4Frz0es-cQnM2_mmJX5cJQix_HUVsCj_M71dwul8SUMtlUMvx64Q6X4jFEFbaenBPOkVrjmPi9GEq1JwsBYyD4-cbXSg4HImRBhE_MQ6uy-Wq2SBeyYRjJEFwWHu7INnw5c9w4dWSUY6dl7SCYWVYsuxwTRgkRGBXDrEE6EwRtUtY8YJB5yOt8isM-lFZTtU3-6B7Aj-d-BV3eij3PgO6GpiY00Z2fIObk4EfNh6Mm0pI5UZ97ud6llwfZCYgZQYo8Pwck5rMBd0-CyCj5wmUBVFhXIpZQ-SLZlNwbI4-FN-PxdQkIzoOMKIxjGeJMA1Zzh_Jj23lTJHTrc-ZIec_Mc4iDvmxi7i0mbOJ7x2cnIL1x97IH_sBrWm0Tg0CkNPPCK1OGIbGfEQGu7qM-i8YaOO4zVW58CVOE_MQFDdtiSvw4y4ESuB0YgvA_LB3hHBhFMpCLrhTaJmo_QVgGflAXbFLXDLmjxfDQLNL3ZS1VKrYug1JIigWTZEK-B7ocHFhKP0FpliwY0TJHQSAOaFIbR-mv2gNLlF9Y43i12JQQ5OGkNUWeFQXefXRs662rmdQACYIvcZkdA68ZUpwiJ1eVfu5N3E8nBbhBJNX5O3yIj2jRo4W1_D3MIPOpLvgPS_MTapSi8-EAn_Rs8oFYXV1CWEWzsNaYQfdUDwOe3jDz5BN3en5nNhT6Xp7kr0-U5LgwWf9w_Y6SXaXPY47NSpZlvI4_dneCczxN-G0VzR3rz-o-8PZi3eBBVo9kbIKwofc6q_ySy-L2icBTYQcOCQUjV6pz_tQjF2FHoqHH95VIFjX74tszpTQco1_6td1b-nZdERRMkrSkqcaQo2BmT9uCeNtoBRmrF1TtT_lrYLQDTSKPp1oFOpB4ADDyybFDkWNEJ9zKD7pro_uEN-GealkI7FUDc8-D_Hyl40xtU6EA0uDx9dHVkszAWlMUuIKFX4DQhu_ZWKFQPk_liMygM-7rIRuhSCATA9cbCh_SEdLGsppriM1NAxGc-Ffk6htJ5HL2LJ-xjrFF1mbZfHDqxYwXaD34Z3S3x7Y5DjyLJ0lSFOK-8th22oyd-8PjRyX9iiGolnexLJzKo_kRlcW9lIos8WOfLk_cNPzsCldVAqGj73aq7jfo3YL7YynQOuHrgf8Q5WtmPz8ILXIiRX1Zsz8xLbSttGkMyoKIiBDTwsShUswnR8rbZWNMTlNEdfWPeF45trm8NT5ZT2t54MxxejQb-PpdzxfrlZL8tR4FsCHcuSunH9ioKg6SSdKpTS280O-grVMiDfXpts4l11TMhmgjuLDYeZejNIUvHVF2YdDu-XPZ7vQCTaG6Oulz52MbVKu433A5HkKJ-yRqsAkCocBYRpG24XJIGIc-A3JiNVzv3BZHiQX0RXvVCYndkq1BAnbESP9t4ZvQnQbyOGsmyrJsYpfW0nSmn2-TKSde91JmugqtDI7ouXC7AOCdw417wziFOrHa-wKrtkth-VnYPXcSNWfqm5Z48LQicQUke_o32xlADT3ou2dVilm1zcQBrPjJLQF99oR0w79i8WClUhVlzpcM9IDN7jqVbpgHYhRMeL3tZ1G2eoMwxRIKbYxcYMh3r1ovpTbqRgnPkrE5DOFxDtPg5ZmGUu8sH8DL88HmJ12ZAC1j8LKi5-7dJm5HkFUICXzp2vME3jTe7jXDh4YKp3Ssg9kxfPtQjyHdPuZLtiFAxS4IMG_T38Vw5CZemZeY7ecS0u_JSti397VGzZqv9jXNJQep4C7yzqVu47Qf9WWco1TOQvKUENUljn6HjIETgjY3u929fmiuMJLMRvQEzqb73KMfOl4Y9ujmGkSXdqMOiypT3IMsxYOxpQlVC9rVNziBVtHTAa0AwDSnEUk5rhThFO39CZ7Q4APmNLWZ7shEYRpqfzsIfs9XoLGdwEon5OZFxWvMdEg1EuG3IgXN8JrrB5udw8eA5LKnvz_EIeqFB-U33zPvnS4a1jUW8xbOmwL9pWcoTgNH_84e6Y8wxnvGF5I3LxFMX8skObAJq9j2zedToE1HCqWC9D9pFfi_ApICCmfNmxFj_Gs_xIzT6MxJW1Cd_RMV-4FJxXEMgghEjQTHmdlXYEvnb4xSX-cYrzGhBYe3IjW7aH0f9zzdYoS8wex6AML-TmU-jkBBrNPRFSqcvcgt79eEQE5jgXoSKG5_YU5NG4jAWxK4vZpcvoiPdNoiF0-W2rHRy7Dd2ylnzhx9_CJiOY9qqpMK5uwua5dXmkKvRiydztAme3cMai-NmbWcsxAFPn2S9bG8e1HVkaiSd6jA&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTulv9b1UQu5PXKQrDdK3OkY51cPbZ7nSabR8KqEbn-H429hasavwHTdSXqI9PzIKor5l64zUDNGhdpx93YsPEK6Mr5BA)

**COMMENT** stores a comment about a database object.

To modify a comment, issue a new **COMMENT** command for the same object. Only one comment string is stored for each object. To remove a comment, write NULL in place of the text string. Comments are automatically dropped when the object is dropped.

Comments can be viewed using **psql** 's **\d** family of commands. Other user interfaces to retrieve comments can be built atop the same built-in functions that **psql** uses, namely **obj_description** , **col_description** , and **shobj_description** (see in the documentation).

## Parameters

*object_name*

*table_name.column_name*
*agg_name*
*constraint_name*
*func_name*
*op*
*rule_name*
*trigger_name*
: The name of the object to be commented. Names of tables, aggregates, domains, functions, indexes, operators, operator classes, operator families, sequences, text search objects, types, and views can be schema-qualified.

*agg_type*
: An input data type on which the aggregate function operates. To reference a zero-argument aggregate function, write * in place of the list of input data types.

*sourcetype*
: The name of the source data type of the cast.

*targettype*
: The name of the target data type of the cast.

*argmode*
: The mode of a function argument: IN, OUT, INOUT, or VARIADIC. If omitted, the default is IN. Note that **COMMENT ON FUNCTION** does not actually pay any attention to OUT arguments, since only the input arguments are needed to determine the function's identity. So it is sufficient to list the IN, INOUT, and VARIADIC arguments.

*argname*
: The name of a function argument. Note that **COMMENT ON FUNCTION** does not actually pay any attention to argument names, since only the argument data types are needed to determine the function's identity.

*argtype*
: The data **type** (s) of the function's arguments (optionally schema-qualified), if any.

*large_object_oid*
: The OID of the large object.

**PROCEDURAL**
: This is a noise word.

*text*

The new comment, written as a string literal; or NULL to drop the comment.

## Notes

There is presently no security mechanism for comments: any user connected to a database can see all the comments for objects in that database (although only superusers can change comments for objects that they don't own). For shared objects such as databases, roles, and tablespaces comments are stored globally and any user connected to any database can see all the comments for shared objects. Therefore, don't put security-critical information in comments.

## Examples

Attach a comment to the table mytable:

```
COMMENT ON TABLE mytable IS 'This is my table.';
```

Remove it again:

```
COMMENT ON TABLE mytable IS NULL;
```

Some more examples:

```
COMMENT ON AGGREGATE my_aggregate (double precision) IS 'Computes sample variance';
COMMENT ON CAST (text AS int4) IS 'Allow casts from text to int4';
COMMENT ON COLUMN my_table.my_column IS 'Employee ID number';
COMMENT ON CONVERSION my_conv IS 'Conversion to UTF8';
COMMENT ON DATABASE my_database IS 'Development Database';
COMMENT ON DOMAIN my_domain IS 'Email Address Domain';
COMMENT ON FUNCTION my_function (timestamp) IS 'Returns Roman Numeral';
COMMENT ON INDEX my_index IS 'Enforces uniqueness on employee ID';
COMMENT ON LANGUAGE plpython IS 'Python support for stored procedures';
COMMENT ON LARGE OBJECT 346344 IS 'Planning document';
COMMENT ON OPERATOR ^ (text, text) IS 'Performs intersection of two texts';
COMMENT ON OPERATOR - (NONE, text) IS 'This is a prefix operator on text';
COMMENT ON OPERATOR CLASS int4ops USING btree IS '4 byte integer operators for btrees';
COMMENT ON OPERATOR FAMILY integer_ops USING btree IS 'all integer operators for btrees';
COMMENT ON ROLE my_role IS 'Administration group for finance tables';
COMMENT ON RULE my_rule ON my_table IS 'Logs updates of employee records';
COMMENT ON SCHEMA my_schema IS 'Departmental data';
COMMENT ON SEQUENCE my_sequence IS 'Used to generate primary keys';
COMMENT ON TABLE my_schema.my_table IS 'Employee Information';
COMMENT ON TABLESPACE my_tablespace IS 'Tablespace for indexes';
COMMENT ON TEXT SEARCH CONFIGURATION my_config IS 'Special word filtering';
COMMENT ON TEXT SEARCH DICTIONARY swedish IS 'Snowball stemmer for swedish language';
COMMENT ON TEXT SEARCH PARSER my_parser IS 'Splits text into words';
COMMENT ON TEXT SEARCH TEMPLATE snowball IS 'Snowball stemmer';
COMMENT ON TRIGGER my_trigger ON my_table IS 'Used for RI';
COMMENT ON TYPE complex IS 'Complex number data type';
COMMENT ON VIEW my_view IS 'View of departmental costs';
```

## Compatibility

There is no **COMMENT** command in the SQL standard.

## Referenced By

**[psql](https://linux.die.net/man/1/psql)** (1)