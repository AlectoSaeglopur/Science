
/* LIBRARIES */

#include <stdio.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>



/* PROTOTYPES */

uint8_t crc_8( uint8_t* msg, uint16_t size );
uint16_t crc_16( uint8_t* msg, uint16_t size );
uint32_t crc_32( uint8_t* msg, uint16_t size );
void flip_endianess( uint8_t* msg, uint16_t size );



/* DEFINES AND CONSTANTS */

const uint8_t poly8 = 0x31;                                                 // CRC-8 generator polynomial (e.g. 0x31 for NRSC-5 means g(x) = x^8 +x^5 +x^4 +1)
const uint8_t init8 = 0xFF;                                                 // CRC-8 initial condition shift register
const uint8_t outmask8 = 0x00;                                              // CRC-8 mask for final XOR operation
const bool inrev8 = false;                                                  // CRC-8 reverse input message bytes endianess
const bool outrev8 = false;                                                 // CRC-8 reverse output CRC bytes endianess

const uint16_t poly16 = 0x1021;                                             // CRC-16 generator polynomial (e.g. 0x1021 for CCITT means g(x) = x^16 +x^12 +x^5 +1)
const uint16_t init16 = 0x0000;                                             // CRC-16 initial condition shift register
const uint16_t outmask16 = 0x0000;                                          // CRC-16 mask for final XOR operation
const bool inrev16 = false;                                                 // CRC-16 reverse input message bytes endianess
const bool outrev16 = false;                                                // CRC-16 reverse output CRC bytes endianess

const uint32_t poly32 = 0x04C11DB7;                                         // CRC-32 generator polynomial (e.g. 0x04C11DB7 for ISO-HDLC)
const uint32_t init32 = 0xFFFFFFFF;                                         // CRC-32 initial condition shift register
const uint32_t outmask32 = 0xFFFFFFFF;                                      // CRC-32 mask for final XOR operation
const bool inrev32 = true;                                                  // CRC-32 reverse input message bytes endianess
const bool outrev32 = true;                                                 // CRC-32 reverse output CRC bytes endianess



/* MAIN */

int main()
{
  uint16_t size = 3;                                                        // Message length (in bytes)
  uint8_t msg[] = {0x31,0x27,0x9D};                                         // Message bytes

  uint8_t crc8;
  uint16_t crc16;
  uint32_t crc32;

  crc8 = crc_8(msg, size);
  printf("\n * CRC8 = 0x%2X\n", crc8);

  crc16 = crc_16(msg, size);
  printf("\n * CRC16 = 0x%4X\n", crc16);

  crc32 = crc_32(msg, size);
  printf("\n * CRC32 = 0x%8X\n", crc32);
}



/* FUNCTIONS */

uint8_t crc_8( uint8_t* msg, uint16_t size )
{
    uint8_t i;
    uint8_t crc = init8;
    // revert input array
    if (true == inrev8)
    {
      flip_endianess(msg, size);
    }
    // estimate reminder
    while (size--)
    {
      crc ^= *msg++;
      for (i=0; i < 8; i++)
      {
        crc = (crc & 0x80) ? ((crc << 1) ^ poly8) : (crc << 1);
      }
    }
    // revert output CRC
    if (true == outrev8)
    {
      flip_endianess(&crc, 1);
    }
    // apply output mask
    crc ^= outmask8;
    return crc;
}

uint16_t crc_16( uint8_t* msg, uint16_t size )
{
  uint8_t i;
  uint16_t crc = init16;
  // revert input array
  if (true == inrev16)
  {
    flip_endianess(msg, size);
  }
  // estimate reminder
  while (size--)
  {
    crc ^= (*msg++ << 8);
    for (i=0; i < 8; i++)
    {
      crc = (crc & 0x8000) ? ((crc << 1) ^ poly16) : (crc << 1);
    }
  }
  // revert output CRC
  if (true == outrev16)
  {
    uint8_t inv_crc[2];
    inv_crc[0] = (uint8_t)((crc >> 8) & 0x00FF);
    inv_crc[1] = (uint8_t)(crc & 0x00FF);
    flip_endianess(inv_crc, 2);
    crc = (inv_crc[1] << 8) + inv_crc[0];
  }
  // apply output mask
  crc ^= outmask16;
  return crc;
}

uint32_t crc_32( uint8_t* msg, uint16_t size )
{
  uint8_t i;
  uint32_t crc = init32;
  // revert input array
  if (true == inrev32)
  {
    flip_endianess(msg, size);
  }
  // estimate reminder
  while (size--)
  {
    crc ^= (*msg++ << 24);
    for (i=0; i < 8; i++)
    {
      crc = (crc & 0x80000000) ? ((crc << 1) ^ poly32) : (crc << 1);
    }
  }
  // revert output CRC
  if (true == outrev32)
  {
    uint8_t inv_crc[4];
    inv_crc[0] = (uint8_t)((crc >> 24) & 0x000000FF);
    inv_crc[1] = (uint8_t)((crc >> 16) & 0x000000FF);
    inv_crc[2] = (uint8_t)((crc >> 8) & 0x000000FF);
    inv_crc[3] = (uint8_t)(crc & 0x000000FF);
    flip_endianess(inv_crc, 4);
    crc = (((uint32_t)inv_crc[3]) << 24) + (((uint32_t)inv_crc[2]) << 16) + (((uint32_t)inv_crc[1]) << 8) + ((uint32_t)inv_crc[0]);
  }
  // apply output mask
  crc ^= outmask32;
  return crc;
}

void flip_endianess( uint8_t* msg, uint16_t byte_size )
{
  uint8_t *tmp = (uint8_t *)calloc(byte_size, sizeof(uint8_t));
  uint16_t bit_len = (byte_size << 3);
  uint16_t j, byte_idx;
  uint8_t bit_idx, bit_rd;

  for (j=0; j<bit_len; j++)
  {
    byte_idx = (j >> 3);
    bit_idx = (j & 0x0007);
    bit_rd = (msg[byte_idx] >> (7 - bit_idx)) & 0x01;
    tmp[byte_idx] |= (bit_rd << bit_idx);
  }
  memcpy(msg, tmp, byte_size);
  free(tmp);
}
