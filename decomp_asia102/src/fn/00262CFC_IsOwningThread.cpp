// D3FN 00262CFC IsOwningThread ret=r3 depth=2
// (12 callers): 1 when the global at 019BD94C is 0, or the thread's id (thread-local: r13 - 0x6EF8, set up first by
// 008AEFC4 when r13 - 0x6EEC is 0) is the one at 019BD948; else 0.
// D3ALSO 008AEFC4
#include "cpu/decomp.h"

template <class M> void d3_IsOwningThread(ppu_context* ctx)
{
    if (!M::r32(0x019BD94C)) {
        ctx->gpr[3] = 1;
        return;
    }
    const uint32_t tls = (uint32_t)ctx->gpr[13];
    if (!M::r32(tls - 0x6EEC)) {
        const uint64_t sp = ctx->gpr[1];
        ctx->gpr[1] = sp - 0x80;
        D3_CALL(M, ctx, 008AEFC4);
        ctx->gpr[1] = sp;
    }
    ctx->gpr[3] = M::r32(tls - 0x6EF8) == M::r32(0x019BD948) ? 1 : 0;
}
template void d3_IsOwningThread<MemDirect>(ppu_context*);
template void d3_IsOwningThread<MemOverlay>(ppu_context*);
