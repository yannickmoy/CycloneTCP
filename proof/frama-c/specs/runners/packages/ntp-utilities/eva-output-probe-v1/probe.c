unsigned g[4];
void entry(void){g[0]=1;/*@ assert positive_post: g[0]==1; */}
void falseEntry(void){g[0]=1;/*@ assert negative_post: \false; */}
