// D3FN 00E1CE5C VertexConstants ret=none unused=r3 depth=2
// cellGcmSetVertexProgramParameterBlock(context, first constant, count, data).
#include "d3/vertex_constants.h"

D3_LIFTED_DECL(00E1CE5C);

template <class M> void d3_VertexConstants(ppu_context* ctx)
{
    if (!vertex_constants::put<M>((uint32_t)ctx->gpr[3], (uint32_t)ctx->gpr[4], (uint32_t)ctx->gpr[5], (uint32_t)ctx->gpr[6])) D3_LIFTED(M, ctx, 00E1CE5C);
}
template void d3_VertexConstants<MemDirect>(ppu_context*);
template void d3_VertexConstants<MemOverlay>(ppu_context*);
