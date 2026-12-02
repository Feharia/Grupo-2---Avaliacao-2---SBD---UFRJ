std::uint32_t detail::static_hash_bucket(const Key& key, std::uint32_t buckets) {
    // Os construtores de HashFile/HashIndex garantem buckets > 0.
    std::int64_t value;
    if (const auto p = std::get_if<std::int32_t>(&key)) value = *p;
    else if (const auto q = std::get_if<std::int64_t>(&key)) value = *q;
    else return static_cast<std::uint32_t>(hash_key(key, 0) % buckets);
    const auto remainder = value % static_cast<std::int64_t>(buckets);
    return static_cast<std::uint32_t>(remainder < 0 ? remainder + buckets : remainder);
}

