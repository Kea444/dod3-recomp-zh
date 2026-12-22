// D3FN 00F4D2C4 DispatchMaskedEntries100b ret=r3 depth=2
// (list, arg, mask bits) (1 caller): d3/masked_dispatch.h with 100-byte records and 12-byte items, calling 00F4C058
// (instruction text compared with 00F49C74).
// D3ALSO 00F4C058
#include "d3/masked_dispatch.h"

template <class M> void d3_DispatchMaskedEntries100b(ppu_context* ctx)
{
    ctx->gpr[3] = masked_dispatch::run<M>(ctx, 100, 0xD0, [](ppu_context* c) { D3_CALL(M, c, 00F4C058); }, 12);
}
template void d3_DispatchMaskedEntries100b<MemDirect>(ppu_context*);
template void d3_DispatchMaskedEntries100b<MemOverlay>(ppu_context*);
