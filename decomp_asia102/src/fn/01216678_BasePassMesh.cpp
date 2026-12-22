// D3FN 01216678 BasePassMesh ret=none unused=r3,f1 depth=4
// The base pass's draw of one mesh without light maps (base_pass_mesh.h).
// D3ALSO 00704260 00251A38 00FC4160 00FC3DB0 00703928
#include "d3/base_pass_mesh.h"

template <class M> void d3_BasePassMesh(ppu_context* ctx)
{
    base_pass::draw_mesh<M>(ctx, (uint32_t)ctx->gpr[3], (uint32_t)ctx->gpr[4]);
}
template void d3_BasePassMesh<MemDirect>(ppu_context*);
template void d3_BasePassMesh<MemOverlay>(ppu_context*);
