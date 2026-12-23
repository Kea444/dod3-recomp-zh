// D3FN 001BDF40 UpdateStaticEnvironment ret=none unused=r3,f1,v2 depth=4
// Fallback to the lifted body: 102 check: state+0x440 differs (3D075590 vs 3C2580D1) in 4 of 112 calls
#include "cpu/decomp.h"
#include "d3/gcm.h"
D3_LIFTED_DECL(001BDF40);
template <class M> void d3_UpdateStaticEnvironment(ppu_context* ctx)
{
    D3_LIFTED(M, ctx, 001BDF40);
}
template void d3_UpdateStaticEnvironment<MemDirect>(ppu_context*);
template void d3_UpdateStaticEnvironment<MemOverlay>(ppu_context*);
