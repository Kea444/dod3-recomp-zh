// D3FN 000107DC appMalloc ret=r3 depth=2
// D3ALSO 01418C30 008CDCE0 008CD760 008CDAF8 008C46B0 008CD698 008C1C38 008C3974 008C431C 008C2828 00049D20 000C4800
// appMalloc(size, alignment): GMalloc's slot 8, GMalloc made first if there is none.
#include "d3/locked_malloc.h"

template <class M> void d3_appMalloc(ppu_context* ctx)
{
    const uint64_t size = ctx->gpr[3], align = ctx->gpr[4], sp = ctx->gpr[1];
    ctx->gpr[1] = sp - 0x80;
    uint32_t self = M::r32(d3mem::kGMalloc);
    if (!self) {
        D3_CALL(M, ctx, 008EBDD0);
        self = M::r32(d3mem::kGMalloc);
    }
    const uint32_t code = d3mem::slot<M>(self, 8);
    if (code == d3mem::kMallocCode) d3mem::locked_malloc<M>(ctx, self, (uint32_t)size, (uint32_t)align);
    else {
        ctx->gpr[3] = self;
        ctx->gpr[4] = size;
        ctx->gpr[5] = align;
        d3_icall<M>(ctx, code);
    }
    ctx->gpr[1] = sp;
}
template void d3_appMalloc<MemDirect>(ppu_context*);
template void d3_appMalloc<MemOverlay>(ppu_context*);
