bool isPalindrome(int x) {
    double  r,s=0;
    int temp = x;
 if(x<0)
 {
    return false;
 }
 else
 {
    while(x!=0)
    {
        r=x%10;
        s=s*10+r;
        x=x/10;
    }
 }
     return s == temp;
}
