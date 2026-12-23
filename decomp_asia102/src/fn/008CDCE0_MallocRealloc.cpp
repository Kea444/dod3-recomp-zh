// D3FN 008CDCE0 MallocRealloc ret=r3 depth=2
// D3ALSO 008CD760 008CDAF8 008C46B0 008CD698 008C1C38 008C3974 008C431C 008C2828
// The game's allocator object, slot 0xC: Realloc(block, size, alignment): a new block, the bytes copied, the old block
// freed, both through the object's own slots (8CD6A0 and 8CDA38, called here directly when that is what they are).
#include "d3/heap.h"

D3_LIFTED_DECL(008CDCE0);

namespace {
template <class M> inline uint32_t slot(uint32_t self, uint32_t at) { return M::r32(M::r32(M::r32(self) + at)); }

template <class M> inline uint32_t get(ppu_context* ctx, uint64_t self, uint32_t size, uint64_t align)
{
    const uint32_t code = slot<M>((uint32_t)self, 8);
    if (code == 0x008CD760) return heap::malloc_any<M>(ctx, self, size, (uint32_t)align);
    const uint64_t sp = ctx->gpr[1];
    ctx->gpr[1] = sp - 0xA0;
    ctx->gpr[3] = self;
    ctx->gpr[4] = size;
    ctx->gpr[5] = align;
    d3_icall<M>(ctx, code);
    ctx->gpr[1] = sp;
    return (uint32_t)ctx->gpr[3];
}

template <class M> inline void give(ppu_context* ctx, uint64_t self, uint32_t mem)
{
    const uint32_t code = slot<M>((uint32_t)self, 0x10);
    if (code == 0x008CDAF8 && heap::free_any<M>(ctx, mem)) return;
    const uint64_t sp = ctx->gpr[1];
    ctx->gpr[1] = sp - 0xA0;
    ctx->gpr[3] = self;
    ctx->gpr[4] = mem;
    d3_icall<M>(ctx, code);
    ctx->gpr[1] = sp;
}
}  // namespace

template <class M> void d3_MallocRealloc(ppu_context* ctx)
{
    const uint64_t self = ctx->gpr[3], align = ctx->gpr[6];
    uint32_t mem = (uint32_t)ctx->gpr[4];
    const uint32_t size = (uint32_t)ctx->gpr[5];
    const uint32_t empty = M::r32(heap::kEmpty);        // what stands for a block of no bytes
    if (!mem && !size) {
        if (!empty) return D3_LIFTED(M, ctx, 008CDCE0);
        ctx->gpr[3] = empty;
        return;
    }
    if (mem == empty) {
        if (!size) {
            ctx->gpr[3] = 0;
            return;
        }
        mem = 0;
    }
    uint32_t now = 0;
    if (!mem) now = get<M>(ctx, self, size, align);
    else {
        if (size) {
            now = get<M>(ctx, self, size, align);
            const uint32_t had = heap::usable<M>(mem), n = size < had ? size : had;
            if (n) M::move(now, mem, n);
        }
        give<M>(ctx, self, mem);
    }
    ctx->gpr[3] = now;
}
template void d3_MallocRealloc<MemDirect>(ppu_context*);
template void d3_MallocRealloc<MemOverlay>(ppu_context*);
