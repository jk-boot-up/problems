package com.jk.explore.problems.leetcode.p1547.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinCostToCutStickTest {

    private final MinCostToCutStick solution = new MinCostToCutStick();

    @Test
    void examples() {
        assertEquals(16, solution.minCost(7, new int[]{1, 3, 4, 5}));
        assertEquals(22, solution.minCost(9, new int[]{5, 6, 1, 4, 2}));
        assertEquals(2, solution.minCost(2, new int[]{1}));
    }
}
