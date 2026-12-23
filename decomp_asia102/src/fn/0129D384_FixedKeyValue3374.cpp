// D3FN 0129D384 FixedKeyValue3374 ret=none
// (out, map) (1 caller): *out = the map's value for the key 01A23574 (d3/map_fixed_key.h; a missing key reads the
// word at guest address 0, as the original does).
#include "d3/map_fixed_key.h"

template <class M> void d3_FixedKeyValue3374(ppu_context* ctx)
{
    M::w32((uint32_t)ctx->gpr[3], M::r32(mapkey::value_at<M>((uint32_t)ctx->gpr[4], 0x01A23574u)));
}
template void d3_FixedKeyValue3374<MemDirect>(ppu_context*);
template void d3_FixedKeyValue3374<MemOverlay>(ppu_context*);
