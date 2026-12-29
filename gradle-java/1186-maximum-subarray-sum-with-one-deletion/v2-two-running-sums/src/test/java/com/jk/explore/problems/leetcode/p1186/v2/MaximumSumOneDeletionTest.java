package com.jk.explore.problems.leetcode.p1186.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumSumOneDeletionTest {

    private final MaximumSumOneDeletion solution = new MaximumSumOneDeletion();

    @Test
    void examples() {
        assertEquals(4, solution.maximumSum(new int[]{1, -2, 0, 3}));
        assertEquals(3, solution.maximumSum(new int[]{1, -2, -2, 3}));
        assertEquals(-1, solution.maximumSum(new int[]{-1, -1, -1, -1}));
        assertEquals(-5, solution.maximumSum(new int[]{-5}));
        assertEquals(12, solution.maximumSum(new int[]{4, -9, 8, -1}));
    }
}
