// D3FN 01418D50 LockedFree ret=r3 depth=2
// D3ALSO 00049D20 000C4800 008CDCE0 008CD760 008CDAF8 008C46B0 008CD698 008C1C38 008C3974 008C431C 008C2828
// GMalloc's slot 0x10, Free(block): the lock, the allocator's Free, the lock given back. No block: nothing.
#include "d3/locked_malloc.h"

template <class M> void d3_LockedFree(ppu_context* ctx)
{
    d3mem::locked_free<M>(ctx, (uint32_t)ctx->gpr[3], (uint32_t)ctx->gpr[4]);
}
template void d3_LockedFree<MemDirect>(ppu_context*);
template void d3_LockedFree<MemOverlay>(ppu_context*);
