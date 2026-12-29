package com.jk.explore.problems.leetcode.p3105.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LongestMonotonicSubarrayTest {

    private final LongestMonotonicSubarray solution = new LongestMonotonicSubarray();

    @Test
    void examples() {
        assertEquals(2, solution.longestMonotonicSubarray(new int[]{1, 4, 3, 3, 2}));
        assertEquals(1, solution.longestMonotonicSubarray(new int[]{3, 3, 3, 3}));
        assertEquals(3, solution.longestMonotonicSubarray(new int[]{3, 2, 1}));
        assertEquals(4, solution.longestMonotonicSubarray(new int[]{5, 1, 2, 3, 9, 4}));
    }
}
