package com.jk.explore.problems.leetcode.p3487.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class UniqueSubarraySumTest {

    private final UniqueSubarraySum solution = new UniqueSubarraySum();

    @Test
    void examples() {
        assertEquals(15, solution.maxSum(new int[]{1, 2, 3, 4, 5}));
        assertEquals(1, solution.maxSum(new int[]{1, 1, 0, 1, 1}));
        assertEquals(3, solution.maxSum(new int[]{1, 2, -1, -2, 1, 0, -1}));
        assertEquals(-5, solution.maxSum(new int[]{-100, -5, -5}));
    }
}
