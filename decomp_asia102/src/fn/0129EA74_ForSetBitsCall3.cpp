// D3FN 0129EA74 ForSetBitsCall3 ret=r3 depth=2
// (a, b, mask) (3 callers): d3/for_set_bits.h with 100-byte groups and 24-byte entries, calling 0129E310.
// D3ALSO 0129E310
#include "d3/for_set_bits.h"

template <class M> void d3_ForSetBitsCall3(ppu_context* ctx)
{
    ctx->gpr[3] = for_set_bits::run<M>(ctx, (uint32_t)ctx->gpr[3], (uint32_t)ctx->gpr[4], (uint32_t)ctx->gpr[5], 100, 24, 0xD0,
                                       [](ppu_context* c) { D3_CALL(M, c, 0129E310); });
}
template void d3_ForSetBitsCall3<MemDirect>(ppu_context*);
template void d3_ForSetBitsCall3<MemOverlay>(ppu_context*);
