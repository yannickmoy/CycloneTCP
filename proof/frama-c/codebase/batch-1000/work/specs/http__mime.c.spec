@@ contract mimeGetType
requires filename == \null || valid_read_string(filename);
terminates \true; exits \false; assigns \nothing;
@@ loop mimeGetType 0
loop unroll 100;
loop assigns i, m;
loop variant arraysize(mimeTypeList) - i;
