#include <stdio.h>

int main(int argc, char **argv)
{
    if (argc < 2)
    {
        puts("need arg");
        return 1;
    }

    printf("%s", argv[1]);
    return 0;
}
