        if (check_occupancy && !meta_.root_is_leaf && !leaf_ok(b))
            return "folha " + std::to_string(b) + " abaixo da ocupação mínima";
