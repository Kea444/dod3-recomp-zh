// D3FN 0120DC50 MapFindFixedKey2 ret=none
// (out, map): as 0120CAC8 for the key 01A22CEC.
#include "d3/map_fixed_key.h"

template <class M> void d3_MapFindFixedKey2(ppu_context* ctx)
{
    M::w32((uint32_t)ctx->gpr[3], M::r32(mapkey::value_at<M>((uint32_t)ctx->gpr[4], 0x01A22CEC)));
}
template void d3_MapFindFixedKey2<MemDirect>(ppu_context*);
template void d3_MapFindFixedKey2<MemOverlay>(ppu_context*);
