// D3FN 0072BE38 MeshEmitterBox ret=none unused=r3,f1 depth=2
// A mesh emitter's UpdateBoundingBox(DeltaTime) (mesh_emitter.h).
// r3 and f1 stay unused=: the original's are scratch of its particle loop and of 001045A0 and appMemcpy at its end, all
// inside mesh_emitter.h's update_box.
#include "d3/mesh_emitter.h"

template <class M> void d3_MeshEmitterBox(ppu_context* ctx)
{
    w3am::update_box<M>((uint32_t)ctx->gpr[3], (float)ctx->fpr[1]);
}
template void d3_MeshEmitterBox<MemDirect>(ppu_context*);
template void d3_MeshEmitterBox<MemOverlay>(ppu_context*);
