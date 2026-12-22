// D3FN 006901E4 SkelMeshSlot1EC ret=none depth=2
// USkeletalMeshComponent slot 0x1EC (component): with its word at 0x398 set, the base class's slot (00636BD0) with
// (component, that word).
// D3ALSO 00636BD0
#include "cpu/decomp.h"

template <class M> void d3_SkelMeshSlot1EC(ppu_context* ctx)
{
    const uint32_t s = (uint32_t)ctx->gpr[3];
    const uint32_t v = M::r32(s + 0x398);
    if (!v) return;
    const uint64_t sp = ctx->gpr[1];
    ctx->gpr[1] = sp - 0x70;
    ctx->gpr[4] = v;
    D3_CALL(M, ctx, 00636BD0);
    ctx->gpr[1] = sp;
}
template void d3_SkelMeshSlot1EC<MemDirect>(ppu_context*);
template void d3_SkelMeshSlot1EC<MemOverlay>(ppu_context*);
