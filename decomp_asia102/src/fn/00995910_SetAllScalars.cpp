// D3FN 00995910 SetAllScalars ret=r3 unused=f1 depth=3
// One scalar parameter of all the material instances of a pawn (src/d3/pawn_fx.h).
#include "d3/pawn_fx.h"
// D3ALSO 0020A888 00F1F4A0
// f1: when the last instance is one 0020A888 (inlined in pawn_fx.h) skips, the original leaves 0020A888's f1 (the stored
// float); which instance came last and how is known only inside set_all_scalars (Mac's liveness pass to prove unused)
template <class M> void d3_SetAllScalars(ppu_context* ctx)
{
    const uint32_t p = (uint32_t)ctx->gpr[3];
    d3pawn::set_all_scalars<M>(ctx, (uint32_t)ctx->gpr[3], ctx->gpr[4], ctx->fpr[1]);
    // a virtual slot: hand back the original's r3, the count (+0x21A4) its loop read last
    ctx->gpr[3] = M::r32(p + 0x21A4);
}
template void d3_SetAllScalars<MemDirect>(ppu_context*);
template void d3_SetAllScalars<MemOverlay>(ppu_context*);
