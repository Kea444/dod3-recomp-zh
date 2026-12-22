// D3FN 0129DDA8 DrawProxyTeardownB ret=none unused=r3 depth=2
// (object) (2 callers, render thread; 006198A8's frame object among them): d3/draw_proxy_teardown.h with vtable
// 016C7DE8.
// D3ALSO 005F6EA8 00010230
#include "d3/draw_proxy_teardown.h"

template <class M> void d3_DrawProxyTeardownB(ppu_context* ctx)
{
    draw_proxy::teardown<M>(ctx, (uint32_t)ctx->gpr[3], 0x016CA568u);
}
template void d3_DrawProxyTeardownB<MemDirect>(ppu_context*);
template void d3_DrawProxyTeardownB<MemOverlay>(ppu_context*);
