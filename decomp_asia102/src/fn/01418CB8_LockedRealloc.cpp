// D3FN 01418CB8 LockedRealloc ret=r3 depth=2
// D3ALSO 00049D20 000C4800 008CDCE0 008CD760 008CDAF8 008C46B0 008CD698 008C1C38 008C3974 008C431C 008C2828
// GMalloc's slot 0xC, Realloc(block, size, alignment): the lock, the allocator's Realloc, the lock given back.
#include "d3/locked_malloc.h"

template <class M> void d3_LockedRealloc(ppu_context* ctx)
{
    d3mem::locked_realloc<M>(ctx, (uint32_t)ctx->gpr[3], (uint32_t)ctx->gpr[4], (uint32_t)ctx->gpr[5], (uint32_t)ctx->gpr[6]);
}
template void d3_LockedRealloc<MemDirect>(ppu_context*);
template void d3_LockedRealloc<MemOverlay>(ppu_context*);
