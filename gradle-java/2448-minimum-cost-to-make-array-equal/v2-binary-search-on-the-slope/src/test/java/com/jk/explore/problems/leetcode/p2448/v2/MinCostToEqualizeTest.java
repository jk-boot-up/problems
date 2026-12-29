package com.jk.explore.problems.leetcode.p2448.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinCostToEqualizeTest {

    private final MinCostToEqualize solution = new MinCostToEqualize();

    @Test
    void examples() {
        assertEquals(8L, solution.minCost(new int[]{1, 3, 5, 2}, new int[]{2, 3, 1, 14}));
        assertEquals(0L, solution.minCost(new int[]{2, 2, 2, 2, 2}, new int[]{4, 2, 8, 1, 3}));
        assertEquals(999999000000L, solution.minCost(new int[]{1, 1000000}, new int[]{1000000, 1000000}));
    }
}
