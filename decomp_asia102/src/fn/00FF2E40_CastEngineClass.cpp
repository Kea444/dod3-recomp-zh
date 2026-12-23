// D3FN 00FF2E40 CastEngineClass ret=r3 depth=2
// Cast<> (object) (1 caller) to the Engine class whose pointer is kept at 0199B03C: filled on first use by 004B3D68
// ('Engine', 016321E0) and 004B3CBC; then d3/cast.h. 0 for no object.
// D3ALSO 004B3D68 004B3CBC
#include "d3/cast.h"

template <class M> void d3_CastEngineClass(ppu_context* ctx)
{
    const uint32_t o = (uint32_t)ctx->gpr[3];
    if (!o) {
        ctx->gpr[3] = 0;
        return;
    }
    uint32_t cls = M::r32(0x0199B03C);
    if (!cls) {
        const uint64_t sp = ctx->gpr[1];
        ctx->gpr[1] = sp - 0x90;
        ctx->gpr[3] = 0x016321E0;
        D3_CALL(M, ctx, 004B3D68);
        M::w32(0x0199B03C, (uint32_t)ctx->gpr[3]);
        D3_CALL(M, ctx, 004B3CBC);
        ctx->gpr[1] = sp;
        cls = M::r32(0x0199B03C);
    }
    ctx->gpr[3] = d3cast::to<M>(o, cls);
}
template void d3_CastEngineClass<MemDirect>(ppu_context*);
template void d3_CastEngineClass<MemOverlay>(ppu_context*);
