// D3FN 001C3170 TickLightEnvironment ret=none unused=r3,f1,v2 depth=3
// Fallback to the lifted body: 102 check: same state+0x440 difference (likely light_env.h shared logic)
#include "cpu/decomp.h"
#include "d3/gcm.h"
D3_LIFTED_DECL(001C3170);
template <class M> void d3_TickLightEnvironment(ppu_context* ctx)
{
    D3_LIFTED(M, ctx, 001C3170);
}
template void d3_TickLightEnvironment<MemDirect>(ppu_context*);
template void d3_TickLightEnvironment<MemOverlay>(ppu_context*);
