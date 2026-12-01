        if (check_occupancy && !meta_.root_is_leaf && h.next != 0 && !leaf_ok(b))
            return "folha " + std::to_string(b) + " abaixo da ocupação mínima";
