// D3FN 0076437C RequestDefaultView2 ret=none depth=2
// (object) (1 caller): the 00764048 form: while the word at 01A12CB8 is set, 008B38D8 (its 0x190, 1, a frame block
// { 0, -1, -1, -1, -1, 0 } the callee reads).
// D3ALSO 008B38D8
#include "cpu/decomp.h"

template <class M> void d3_RequestDefaultView2(ppu_context* ctx)
{
    if (!M::r32(0x01A12CB8)) return;
    const uint64_t sp = ctx->gpr[1];
    const uint32_t fr = (uint32_t)(sp - 0x90);
    static const uint32_t kBlock[6] = { 0, 0xFFFFFFFFu, 0xFFFFFFFFu, 0xFFFFFFFFu, 0xFFFFFFFFu, 0 };
    for (uint32_t k = 0; k < 6; k++) M::w32(fr + 0x70 + k * 4, kBlock[k]);
    ctx->gpr[1] = fr;
    ctx->gpr[3] = M::r32((uint32_t)ctx->gpr[3] + 0x190);
    ctx->gpr[4] = 1;
    ctx->gpr[5] = fr + 0x70;
    ctx->gpr[6] = 0xFFFFFFFFFFFFFFFFull;
    ctx->gpr[7] = 0;
    D3_CALL(M, ctx, 008B38D8);
    ctx->gpr[1] = sp;
}
template void d3_RequestDefaultView2<MemDirect>(ppu_context*);
template void d3_RequestDefaultView2<MemOverlay>(ppu_context*);
