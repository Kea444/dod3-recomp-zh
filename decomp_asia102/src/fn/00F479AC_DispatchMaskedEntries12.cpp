// D3FN 00F479AC DispatchMaskedEntries12 ret=r3 depth=2
// (list, arg, mask bits) (1 caller): d3/masked_dispatch.h with 100-byte records and 12-byte items, calling 00F45838.
// D3ALSO 00F45838
#include "d3/masked_dispatch.h"

template <class M> void d3_DispatchMaskedEntries12(ppu_context* ctx)
{
    ctx->gpr[3] = masked_dispatch::run<M>(ctx, 100, 0xD0, [](ppu_context* c) { D3_CALL(M, c, 00F45838); }, 12);
}
template void d3_DispatchMaskedEntries12<MemDirect>(ppu_context*);
template void d3_DispatchMaskedEntries12<MemOverlay>(ppu_context*);
