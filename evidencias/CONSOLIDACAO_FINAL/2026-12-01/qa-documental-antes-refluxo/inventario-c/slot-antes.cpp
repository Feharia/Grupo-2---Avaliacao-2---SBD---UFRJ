    const Slot s = slot_at(p, i);
    if (s.len != 0 && (s.off < h.free_lo || static_cast<std::uint32_t>(s.off) + s.len > page_size(p)))
        malformed("slot com offset fora do bloco");
    return s;
