
/*
 * Example of macro constant, array and function with multiple actions.
 * NB: This is just an example to show macro capabilities, but it's NOT
 *     recommended to use a macro-function like "EXE_MACRO"!
 */

/*** INCLUDES ***/

#include <stdio.h>
#include <stdint.h>
#include <stdbool.h>


/*** DEFINES ***/

#define ONE_CONST           1u
#define ARRAY_CONST         ((uint8_t[]) {0x24, 0x00, 0xAF})
#define EXE_MACRO(w)                        /* macro function with x1 argument */ \
    w*2;                                    /* returns "w*2" as output */ \
    add_one(&w);                            /* invokes external function */ \
    printf("MACR = %d\n",w);                // invokes "printf" function (NB: "printf" returns an "int" as output, however this is discarded since only the 1st output within the macro counts!)


/*** FUNCTIONS ***/          

void add_one( uint16_t * pVal )
{
    *pVal += ONE_CONST;
}


/*** MAIN ***/

int main( void )
{
    uint16_t vkn = 23;
    vkn = EXE_MACRO(vkn);                   // prints 47
    uint8_t * vect = ARRAY_CONST;
    printf("0x%X", vect[2]);                // prints 0xAF, i.e. 3rd element of ARRAY_CONST
}
