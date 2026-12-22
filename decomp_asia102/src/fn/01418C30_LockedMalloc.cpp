// D3FN 01418C30 LockedMalloc ret=r3 depth=2
// D3ALSO 00049D20 000C4800 008CDCE0 008CD760 008CDAF8 008C46B0 008CD698 008C1C38 008C3974 008C431C 008C2828
// GMalloc's slot 8, Malloc(size, alignment): the lock, the allocator's Malloc, the lock given back.
#include "d3/locked_malloc.h"

template <class M> void d3_LockedMalloc(ppu_context* ctx)
{
    d3mem::locked_malloc<M>(ctx, (uint32_t)ctx->gpr[3], (uint32_t)ctx->gpr[4], (uint32_t)ctx->gpr[5]);
}
template void d3_LockedMalloc<MemDirect>(ppu_context*);
template void d3_LockedMalloc<MemOverlay>(ppu_context*);
