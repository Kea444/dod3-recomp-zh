// D3FN 0135B7F8 DrawProxyTeardownC ret=r3 depth=2
// (object) (1 caller, 0076B220; render thread): d3/draw_proxy_teardown.h with vtable 016D1008 (the drawing policy
// factory of 01361994).
// D3ALSO 005F6EA8 00010230
#include "d3/draw_proxy_teardown.h"

template <class M> void d3_DrawProxyTeardownC(ppu_context* ctx)
{
    draw_proxy::teardown<M>(ctx, (uint32_t)ctx->gpr[3], 0x016D1008u);
}
template void d3_DrawProxyTeardownC<MemDirect>(ppu_context*);
template void d3_DrawProxyTeardownC<MemOverlay>(ppu_context*);
