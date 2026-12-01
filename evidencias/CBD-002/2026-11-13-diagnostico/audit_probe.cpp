#include "helpers.hpp"
#include "layer3/storage_manager.hpp"
#include "layer4/buffer_pool.hpp"
#include <cstdlib>
#include <iostream>
#include <new>

static bool audit_track = false;
static std::size_t audit_max_allocation = 0;
static std::size_t audit_total_allocation = 0;
void* operator new(std::size_t n) {
    if (audit_track) {
        audit_max_allocation = std::max(audit_max_allocation, n);
        audit_total_allocation += n;
    }
    if (void* p = std::malloc(n ? n : 1)) return p;
    throw std::bad_alloc();
}
void operator delete(void* p) noexcept { std::free(p); }
void operator delete(void* p, std::size_t) noexcept { std::free(p); }

int main() {
    using namespace cbd;
    {
        BufferPool p(test_config("audit_freed"));
        auto f = p.create("a.dat", FileKind::Data);
        auto [id, g] = p.allocate(f, kNoReservation);
        g.write()[100] = std::byte{77};
        g.reset(); p.flush_all(); p.free_block(id);
        bool accepted = false;
        try { auto stale = p.fetch(id, kRandomReuse, kNoReservation); accepted = true; }
        catch (const std::exception& e) { std::cout << "FREE_PAGE exception=" << e.what() << '\n'; }
        std::cout << "FREE_PAGE fetch_after_free_accepted=" << accepted << '\n';
    }
    {
        BufferPool p(test_config("audit_quota"));
        auto d = p.create("data.dat", FileKind::Data);
        auto ix = p.create("index.dat", FileKind::Index);
        auto [a, ga] = p.allocate(d, kNoReservation); ga.reset();
        auto [b, gb] = p.allocate(d, kNoReservation); gb.reset();
        auto [c, gc] = p.allocate(ix, kNoReservation); gc.reset();
        p.flush_all(); p.invalidate_all();
        auto r = p.reserve(2);
        auto g1 = p.fetch(a, kRandomReuse, r.id());
        auto g2 = p.fetch(b, kRandomReuse, r.id());
        auto g3 = p.fetch(c, kRandomReuse, kNoReservation);
        std::cout << "QUOTA declared=" << r.capacity() << " reservation_pinned=" << r.pinned()
                  << " simultaneous_guards=" << (g1.valid()+g2.valid()+g3.valid()) << '\n';
    }
    {
        auto cfg = test_config("audit_scratch");
        StorageManager sm(cfg);
        const auto s = make_schema({{"id", FieldType::Int32}});
        auto r = sm.reserve(2);
        auto sc = sm.create_scratch(s, r, 2);
        std::int64_t key = 100000;
        while (true) {
            auto rec = encode_record(s, {key--});
            if (!sc.add(detail::make_view(rec, &s))) break;
        }
        audit_track = true;
        sc.sort_by(0);
        audit_track = false;
        std::cout << "SCRATCH rows=" << sc.size() << " budget_bytes=" << 2*cfg.block_size
                  << " max_single_aux_allocation=" << audit_max_allocation
                  << " cumulative_aux_allocation=" << audit_total_allocation << '\n';
    }
    {
        BufferPool p(test_config("audit_io"));
        auto f=p.create("a.dat",FileKind::Data);
        auto [id,g]=p.allocate(f,kNoReservation);g.reset();p.flush_all();p.invalidate_all();
        const auto s0=p.snapshot();
        {auto read=p.fetch(id,kRandomReuse,kNoReservation);}
        {auto read=p.fetch(id,kRandomReuse,kNoReservation);}
        {auto write=p.fetch(id,kRandomReuse,kNoReservation);write.write()[100]=std::byte{7};}
        const auto s1=p.snapshot();
        auto flushed=p.flush_all(); const auto s2=p.snapshot();
        const auto exec=(s1-s0).global,cleanup=(s2-s1).global;
        std::cout << "IO requests=" << exec.requests << " hits=" << exec.hits << " misses=" << exec.misses
                  << " reads=" << exec.reads() << " writes_before_flush=" << exec.writes()
                  << " cleanup_writes=" << cleanup.writes() << " flush_return=" << flushed << '\n';
    }
}
