package com.jk.explore.problems.leetcode.p2918.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinimumEqualSumTest {

    private final MinimumEqualSum solution = new MinimumEqualSum();

    @Test
    void examples() {
        assertEquals(12L, solution.minSum(new int[]{3, 2, 0, 1, 0}, new int[]{6, 5, 0}));
        assertEquals(-1L, solution.minSum(new int[]{2, 0, 2, 0}, new int[]{1, 4}));
        assertEquals(5L, solution.minSum(new int[]{1, 4}, new int[]{5}));
        assertEquals(8L, solution.minSum(new int[]{0, 1}, new int[]{8}));
    }
}
