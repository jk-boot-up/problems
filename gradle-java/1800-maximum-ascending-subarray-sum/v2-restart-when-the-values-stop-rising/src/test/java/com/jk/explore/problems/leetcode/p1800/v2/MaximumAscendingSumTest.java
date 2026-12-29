package com.jk.explore.problems.leetcode.p1800.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumAscendingSumTest {

    private final MaximumAscendingSum solution = new MaximumAscendingSum();

    @Test
    void examples() {
        assertEquals(65, solution.maxAscendingSum(new int[]{10, 20, 30, 5, 10, 50}));
        assertEquals(150, solution.maxAscendingSum(new int[]{10, 20, 30, 40, 50}));
        assertEquals(33, solution.maxAscendingSum(new int[]{12, 17, 15, 13, 10, 11, 12}));
        assertEquals(3, solution.maxAscendingSum(new int[]{3, 3, 3}));
    }
}
