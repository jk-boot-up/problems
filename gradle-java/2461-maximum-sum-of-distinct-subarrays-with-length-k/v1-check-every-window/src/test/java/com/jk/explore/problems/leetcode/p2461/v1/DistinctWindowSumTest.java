package com.jk.explore.problems.leetcode.p2461.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DistinctWindowSumTest {

    private final DistinctWindowSum solution = new DistinctWindowSum();

    @Test
    void examples() {
        assertEquals(15L, solution.maximumSubarraySum(new int[]{1, 5, 4, 2, 9, 9, 9}, 3));
        assertEquals(0L, solution.maximumSubarraySum(new int[]{4, 4, 4}, 3));
        assertEquals(9L, solution.maximumSubarraySum(new int[]{9, 9}, 1));
        assertEquals(12L, solution.maximumSubarraySum(new int[]{1, 2, 1, 5, 6}, 3));
    }
}
