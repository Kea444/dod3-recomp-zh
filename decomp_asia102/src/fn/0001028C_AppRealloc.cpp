// D3FN 0001028C AppRealloc ret=r3 depth=2
// D3ALSO 01418CB8 008CDCE0 008CD760 008CDAF8 008C46B0 008CD698 008C1C38 008C3974 008C431C 008C2828
// appRealloc(block, size, alignment): GMalloc's Realloc, with the proxy that takes the lock (01418CB8) written into it.
#include "d3/locked_malloc.h"

D3_LIFTED_DECL(0001028C);

template <class M> void d3_AppRealloc(ppu_context* ctx)
{
    const uint32_t g = M::r32(d3mem::kGMalloc);
    if (!g) return D3_LIFTED(M, ctx, 0001028C);
    const uint64_t mem = ctx->gpr[3], size = ctx->gpr[4], align = ctx->gpr[5], sp = ctx->gpr[1];
    const uint32_t code = d3mem::slot<M>(g, 0xC);
    ctx->gpr[1] = sp - 0x90;
    if (__builtin_expect(code == d3mem::kReallocCode, 1)) d3mem::locked_realloc<M>(ctx, g, (uint32_t)mem, (uint32_t)size, (uint32_t)align);
    else {
        ctx->gpr[3] = g;
        ctx->gpr[4] = mem;
        ctx->gpr[5] = size;
        ctx->gpr[6] = align;
        d3_icall<M>(ctx, code);
    }
    ctx->gpr[1] = sp;
}
template void d3_AppRealloc<MemDirect>(ppu_context*);
template void d3_AppRealloc<MemOverlay>(ppu_context*);
