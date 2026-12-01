// Integração: efeito observável da função estática em páginas, busca e manutenção.
// Oráculos vêm do domínio e layout, não da função de hash da implementação.
#include "helpers.hpp"
#include "layer3/storage_manager.hpp"
#include "layer3/structures.hpp"
#include "mini_test.hpp"

#include <limits>
#include <vector>

using namespace cbd;

namespace {
AccessPath hash_path(const StorageManager& sm, TableId table, PathKind kind) {
    for (const auto& path : sm.access_paths(table)) if (path.kind == kind) return path;
    throw std::logic_error("caminho hash ausente");
}

std::size_t primary_matches(StorageManager& sm, const AccessPath& path, const Key& key) {
    auto reservation = sm.reserve(2);
    auto cursor = sm.find(path, Point{0, key}, kRandomOnce, reservation);
    std::size_t count = 0;
    while (auto record = cursor.next()) {
        EXPECT_EQ(compare_keys(record->key(0), key), 0);
        ++count;
    }
    return count;
}
}

TEST(HashDomain, InteirosConsecutivosNaoExigemOverflow) {
    StorageManager sm(test_config("hash_domain_consecutive"));
    for (const auto type : {FieldType::Int32, FieldType::Int64}) {
        for (const std::int64_t start : {120000000LL, -51LL}) {
            const auto schema = make_schema({{"k", type, 0, true}, {"pad", FieldType::Char, 1000}});
            const auto name = "seq_"+std::to_string(static_cast<int>(type))+"_"+std::to_string(start);
            const auto table = sm.create_table(name, schema, {StructureKind::Hash, 0, 0.7, 17});
            for (std::int64_t i = 0; i < 51; ++i) sm.insert(table, sm.encode(table, {start+i, std::string("x")}));
            // 4096 - header24; registro <=1008 + slot4 => capacidade4;
            // 51/17=3 registros por bucket no módulo, sem overflow necessário.
            EXPECT_EQ(sm.occupancy(sm.structures(table).front()).overflow, 0u);
            const auto path = hash_path(sm, table, PathKind::PrimaryHash);
            for (std::int64_t i = 0; i < 51; ++i) {
                const Key key = type==FieldType::Int32 ? Key{static_cast<std::int32_t>(start+i)} : Key{start+i};
                EXPECT_EQ(primary_matches(sm, path, key), 1u);
            }
        }
    }
}

TEST(HashDomain, GruposRepetidosNaoColidemArtificialmente) {
    StorageManager sm(test_config("hash_domain_repeated"));
    const auto schema = make_schema({{"k", FieldType::Int32}, {"pad", FieldType::Char, 1000}});
    const auto table = sm.create_table("groups", schema, {StructureKind::Hash, 0, 0.7, 17});
    for (std::int64_t key = 0; key < 17; ++key)
        for (int occurrence = 0; occurrence < 3; ++occurrence)
            sm.insert(table, sm.encode(table, {key, std::string("x")}));
    EXPECT_EQ(sm.occupancy(sm.structures(table).front()).overflow, 0u);
    const auto path = hash_path(sm, table, PathKind::PrimaryHash);
    for (std::int32_t key = 0; key < 17; ++key) EXPECT_EQ(primary_matches(sm, path, Key{key}), 3u);
}

TEST(HashDomain, SecundarioInteiroDispersaEBuscaAposManutencao) {
    StorageManager sm(test_config("hash_domain_secondary"));
    const auto schema = make_schema({{"k", FieldType::Int64, 0, true}});
    const auto table = sm.create_table("secondary", schema, {StructureKind::Heap});
    for (std::int64_t key = -1700; key < 1700; ++key) sm.insert(table, sm.encode(table, {key}));
    const auto index = sm.create_index(table, {StructureKind::SecHash, 0, false});
    // Entrada de 8B(chave)+8B(RID)+4B(slot): capacidade203.
    // O índice é construído sobre os dados existentes, com alvo de carga 0,8.
    auto check = [&](std::int64_t key, std::size_t expected) {
        const auto path = hash_path(sm, table, PathKind::SecondaryHash);
        auto reservation = sm.reserve(2);
        auto cursor = sm.probe(path, Point{0, Key{key}}, kRandomOnce, reservation);
        std::size_t count = 0;
        while (auto rid = cursor.next()) {
            auto record = sm.fetch(table, *rid, kRandomOnce, reservation);
            EXPECT_EQ(record.view.get<std::int64_t>(0), key);
            ++count;
        }
        EXPECT_EQ(count, expected);
    };
    for (const std::int64_t key : {-1700, -1, 0, 1699}) check(key, 1);
    EXPECT_EQ(sm.erase_key(table, 0, Key{std::int64_t(-1)}), 1u);
    sm.reorganize(table);
    check(-1, 0);
    for (const std::int64_t key : {-1700, 0, 1699}) check(key, 1);
    EXPECT_EQ(sm.occupancy(index).overflow, 0u);
}

TEST(HashDomain, ExtremosInt64PreservamBuscaERemocao) {
    StorageManager sm(test_config("hash_domain_extremes"));
    const auto schema = make_schema({{"k", FieldType::Int64, 0, true}});
    const auto table = sm.create_table("extremes", schema, {StructureKind::Hash, 0, 0.7, 17});
    const std::vector<std::int64_t> keys{std::numeric_limits<std::int64_t>::min(), -1, 0,
                                      std::numeric_limits<std::int64_t>::max()};
    for (auto key : keys) sm.insert(table, sm.encode(table, {key}));
    const auto path = hash_path(sm, table, PathKind::PrimaryHash);
    // Resíduos euclidianos calculados à mão; 2^8 = 1 (mod17).
    EXPECT_EQ(sm.bucket_of(path, Key{std::int64_t(-1)}), 16u);
    EXPECT_EQ(sm.bucket_of(path, Key{std::int64_t(0)}), 0u);
    EXPECT_EQ(sm.bucket_of(path, Key{std::numeric_limits<std::int64_t>::min()}), 8u);
    EXPECT_EQ(sm.bucket_of(path, Key{std::numeric_limits<std::int64_t>::max()}), 8u);
    EXPECT_EQ(sm.bucket_of(path, Key{std::numeric_limits<std::int32_t>::min()}), 8u);
    EXPECT_EQ(sm.bucket_of(path, Key{std::numeric_limits<std::int32_t>::max()}), 8u);
    for (auto key : keys) EXPECT_EQ(primary_matches(sm, path, Key{key}), 1u);
    for (auto key : keys) EXPECT_EQ(sm.erase_key(table, 0, Key{key}), 1u);
    for (auto key : keys) EXPECT_EQ(primary_matches(sm, path, Key{key}), 0u);
}

TEST(HashDomain, SecundarioComBucketsFixosNaoCriaOverflowDesnecessario) {
    BufferPool pool(test_config("hash_domain_fixed_index"));
    const auto schema = make_schema({{"k", FieldType::Int64, 0, true}});
    const FileId file = pool.create("fixed.idx", FileKind::Index);
    HashIndex index(pool, file, KeyCodec::for_field(schema.field(0)), 17, true);
    // Teste dirigido com carga200/203, não a escolha automática de alpha0,8.
    // RIDs são valores opacos para o índice; não se busca uma tabela inexistente.
    for (std::int64_t key = -1700; key < 1700; ++key)
        index.add(Key{key}, RID{static_cast<std::uint32_t>(key+1701), 0});
    EXPECT_EQ(index.occupancy().overflow, 0u);
    auto reservation = pool.reserve(2);
    for (const std::int64_t key : {-1700, -1, 0, 1699}) {
        auto cursor = index.probe(Point{0, Key{key}}, kRandomOnce, reservation.id());
        const auto rid = cursor->next();
        ASSERT_TRUE(rid.has_value());
        EXPECT_EQ(rid->block, static_cast<std::uint32_t>(key+1701));
        EXPECT_FALSE(cursor->next().has_value());
    }
}
