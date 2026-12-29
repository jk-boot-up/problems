package com.jk.explore.problems.leetcode.p3010.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ThreePartsMinimumCostTest {

    private final ThreePartsMinimumCost solution = new ThreePartsMinimumCost();

    @Test
    void examples() {
        assertEquals(6, solution.minimumCost(new int[]{1, 2, 3, 12}));
        assertEquals(12, solution.minimumCost(new int[]{5, 4, 3}));
        assertEquals(12, solution.minimumCost(new int[]{10, 3, 1, 1}));
    }
}
