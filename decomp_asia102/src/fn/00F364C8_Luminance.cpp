// D3FN 00F364C8 Luminance ret=f1
// (colour) (1 caller): the colour's dot with the weights at 00103138 (g first, then r, then b, in the original's fused
// order).
#include "cpu/decomp.h"
#include "d3/ppu_double.h"

template <class M> void d3_Luminance(ppu_context* ctx)
{
    using namespace ppud;
    const uint32_t v = (uint32_t)ctx->gpr[3];
    const auto f = [](uint32_t at) { return (double)d3_rf<M>(at); };
    ctx->fpr[1] = madds(f(v + 8), f(0x00103140), madds(f(v), f(0x00103138), muls(f(v + 4), f(0x0010313C))));
}
template void d3_Luminance<MemDirect>(ppu_context*);
template void d3_Luminance<MemOverlay>(ppu_context*);
