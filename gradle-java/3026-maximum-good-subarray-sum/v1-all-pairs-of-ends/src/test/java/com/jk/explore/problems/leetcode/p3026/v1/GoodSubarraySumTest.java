package com.jk.explore.problems.leetcode.p3026.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class GoodSubarraySumTest {

    private final GoodSubarraySum solution = new GoodSubarraySum();

    @Test
    void examples() {
        assertEquals(11L, solution.maximumSubarraySum(new int[]{1, 2, 3, 4, 5, 6}, 1));
        assertEquals(11L, solution.maximumSubarraySum(new int[]{-1, 3, 2, 4, 5}, 3));
        assertEquals(-6L, solution.maximumSubarraySum(new int[]{-1, -2, -3, -4}, 2));
        assertEquals(0L, solution.maximumSubarraySum(new int[]{1, 5}, 1));
    }
}
