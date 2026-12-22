// D3FN 0072B7D0 MeshEmitterTick ret=none unused=r3,f1 depth=2
// D3ALSO 007291A0 00726600 00726EA8 00724D08 00725058 0072511C 00725184 007253BC 0072545C 00726354
// A mesh emitter's Tick(DeltaTime, bSuppressSpawning) (mesh_emitter.h).
// r3 and f1 stay unused=: the original's are what the end of its tick leaves (the turning loop's last particle, the box,
// FinalUpdate), all worked out inside mesh_emitter.h.
#include "d3/mesh_emitter.h"

template <class M> void d3_MeshEmitterTick(ppu_context* ctx)
{
    w3am::mesh_tick<M>(ctx, (uint32_t)ctx->gpr[3], ctx->fpr[1], ctx->gpr[5]);
}
template void d3_MeshEmitterTick<MemDirect>(ppu_context*);
template void d3_MeshEmitterTick<MemOverlay>(ppu_context*);
