// D3FN 012A088C ForSetBitsCall10 ret=r3 depth=2
// (a, b, mask) (3 callers): d3/for_set_bits.h with 96-byte groups and 96-byte entries, calling 012A0128.
// D3ALSO 012A0128
#include "d3/for_set_bits.h"

template <class M> void d3_ForSetBitsCall10(ppu_context* ctx)
{
    ctx->gpr[3] = for_set_bits::run<M>(ctx, (uint32_t)ctx->gpr[3], (uint32_t)ctx->gpr[4], (uint32_t)ctx->gpr[5], 96, 96, 0xD0,
                                       [](ppu_context* c) { D3_CALL(M, c, 012A0128); });
}
template void d3_ForSetBitsCall10<MemDirect>(ppu_context*);
template void d3_ForSetBitsCall10<MemOverlay>(ppu_context*);
