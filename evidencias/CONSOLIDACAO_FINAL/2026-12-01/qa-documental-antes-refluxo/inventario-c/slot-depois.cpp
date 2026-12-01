    const Slot s = slot_at(p, i);
    if (s.len != 0 && (s.off < h.free_hi || static_cast<std::uint32_t>(s.off) + s.len > page_size(p)))
        malformed("slot fora da área de registros");
    return s;
