// Estudo suplementar: reutiliza geração/carga da bancada congelada, sem editá-la.
// Oráculos e pareamento são conferidos pelo runner Python contra a rodada oficial.
// CBD_BENCH_SOURCE é fornecido como caminho da fonte original na compilação.
#define main cbd_bench_original_main
#include CBD_BENCH_SOURCE
#undef main

int main(int argc, char** argv) try {
    if (argc != 2) throw std::invalid_argument("uso: sensibilidade DIRETORIO_NOVO");
    const fs::path out = argv[1];
    Spec spec = spec_padrao();
    const std::set<std::string> wanted{"aluno_heap_sem_indices", "inscricao_heap_sem_indices",
                                       "aluno_bt_dre", "aluno_h_dre"};
    std::erase_if(spec.variants, [&](const VariantDef& v) { return !wanted.contains(v.name); });
    const auto db = generate_base(spec.scale, spec.seed);
    write_base(db, out);
    Csv results(out / "resultados.csv");
    auto header = result_header();
    header.insert(header.end(), {"chunk", "dir_frames", "frames_used"});
    results.row(header);
    for (const Policy policy : spec.policies) {
        const std::string pol = to_string(policy);
        Config cfg;
        cfg.policy = policy;
        cfg.data_dir = out / ("motor_" + pol);
        if (fs::exists(cfg.data_dir)) throw std::runtime_error("diretório do motor já existe");
        Monitor mon(cfg);
        const Built built = build_all(mon, spec, db);
        mon.flush_all(); // carga fora da janela de medição
        auto prepare = [&] {
            if (mon.flush_all() != 0) throw std::runtime_error("flush inesperado entre operações");
            mon.invalidate_all();
        };
        const auto p0 = resolve(mon, built, {"aluno_heap_sem_indices", PathKind::Scan, ""});
        const auto p1 = resolve(mon, built, {"inscricao_heap_sem_indices", PathKind::Scan, ""});
        const JoinInput outer{p0, mon.schema(p0.table).find("dre"), 0};
        const JoinInput inner{p1, mon.schema(p1.table).find("dre"), 1};
        const Cell cell{"natural_join", "maior_maior", "a", ""};
        const std::string variant = "aluno_heap_sem_indices:scan x inscricao_heap_sem_indices:scan";
        for (int rep = 1; rep <= 3; ++rep) {
            // Ordem alternada; cada operação inicia com buffer invalidado.
            const std::array<std::size_t, 2> chunks = rep % 2 ?
                std::array<std::size_t, 2>{16, 26} : std::array<std::size_t, 2>{26, 16};
            for (const std::size_t chunk : chunks) {
                JoinParams params;
                params.chunk = chunk;
                const auto planned = mon.plan_join(JoinAlgorithm::Bnl, outer, inner, 32, params);
                if (!std::holds_alternative<JoinPlan>(planned)) throw std::runtime_error("plano BNL inviável");
                const auto plan = std::get<JoinPlan>(planned);
                if (plan.chunk != chunk || plan.frames_used() > 32) throw std::runtime_error("chunk não efetivo");
                prepare();
                const Measured measured = run_one([&] { return mon.join(JoinAlgorithm::Bnl, outer, inner, 32, {}, params); });
                if (!measured.ok) throw std::runtime_error(measured.reason);
                auto row = result_row(pol, "j_mestre_detalhe", cell, variant, "bnl",
                                      "aluno_heap_sem_indices", "inscricao_heap_sem_indices", 32, rep, measured);
                row.insert(row.end(), {std::to_string(chunk), std::to_string(plan.dir_frames), std::to_string(plan.frames_used())});
                results.row(row);
            }
            const std::array<std::size_t, 3> budgets = rep % 2 ?
                std::array<std::size_t, 3>{2, 4, 8} : std::array<std::size_t, 3>{8, 4, 2};
            for (const std::size_t budget : budgets) {
                for (const PathRef ref : {PathRef{"aluno_bt_dre", PathKind::PrimaryBTree, "dre"},
                                          PathRef{"aluno_h_dre", PathKind::PrimaryHash, "dre"}}) {
                    const auto path = resolve(mon, built, ref);
                    const FieldId field = mon.schema(path.table).find("dre");
                    std::ifstream input(out / "lotes" / ("sel_pt_dre_" + std::to_string(rep) + ".csv"));
                    if (!input) throw std::runtime_error("lote oficial ausente");
                    std::string line;
                    std::getline(input, line);
                    std::vector<Point> points;
                    while (std::getline(input, line)) points.push_back({field, static_cast<std::int32_t>(std::stoll(line))});
                    if (points.size() != 1000) throw std::runtime_error("lote deve conter 1000 chaves");
                    SelectParams params;
                    params.m = budget;
                    params.expected_rows = static_cast<double>(points.size());
                    prepare();
                    const Measured measured = run_one([&] { return mon.select_points(path, points, {}, params); });
                    if (!measured.ok) throw std::runtime_error(measured.reason);
                    auto row = result_row(pol, "sel_pt_dre", {"igualdade_unique", "", "b", "pontual"},
                                          ref.table + ":" + to_string(ref.kind), "", ref.table, "", budget, rep, measured);
                    row.insert(row.end(), {"", "", ""});
                    results.row(row);
                }
            }
        }
    }
    return 0;
} catch (const std::exception& e) {
    std::cerr << e.what() << '\n';
    return 1;
}
