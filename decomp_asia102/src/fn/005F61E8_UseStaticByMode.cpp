// D3FN 005F61E8 UseStaticByMode ret=r3 depth=2
// (mode) (1 caller): one of seven static objects by the mode (0; 1, 6, 7; 2, 8, 9; 3; 4; 5; 10), made on first use
// (d3/static_object.h), then 008B2690 (its word at 0x14). Other modes do nothing.
// D3ALSO 002685C4 008B2690
#include "d3/static_object.h"

template <class M> void d3_UseStaticByMode(ppu_context* ctx)
{
    static const uint32_t kObj[7][2] = {
        { 0x01AD8998, 0x016595B4 }, { 0x01AE2F88, 0x016CC9F4 }, { 0x01AE2FA8, 0x016CCA24 }, { 0x01AD8A20, 0x0165A4EC },
        { 0x01AE2FC8, 0x016CCA54 }, { 0x01AE2FE8, 0x016CCA84 }, { 0x01AE3008, 0x016CCAB4 },
    };
    static const int8_t kByMode[11] = { 0, 1, 2, 3, 4, 5, 1, 1, 2, 2, 6 };
    const int32_t mode = (int32_t)ctx->gpr[3];
    if (mode < 0 || mode > 10) return;
    const uint32_t o = kObj[kByMode[mode]][0], vt = kObj[kByMode[mode]][1];
    const uint64_t sp = ctx->gpr[1];
    ctx->gpr[1] = sp - 0x80;
    if (!M::r8(o + 0x18)) {
        ctx->gpr[1] = sp;
        static_object::make<M>(ctx, o, vt, 0, 0x01AE0000, 0x80);
        ctx->gpr[1] = sp - 0x80;
        ctx->gpr[4] = 1;
    }
    ctx->gpr[3] = M::r32(o + 0x14);
    D3_CALL(M, ctx, 008B2690);
    ctx->gpr[1] = sp;
}
template void d3_UseStaticByMode<MemDirect>(ppu_context*);
template void d3_UseStaticByMode<MemOverlay>(ppu_context*);
