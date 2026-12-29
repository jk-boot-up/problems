package com.jk.explore.problems.leetcode.p2419.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LongestMaximumAndTest {

    private final LongestMaximumAnd solution = new LongestMaximumAnd();

    @Test
    void examples() {
        assertEquals(2, solution.longestSubarray(new int[]{1, 2, 3, 3, 2, 2}));
        assertEquals(1, solution.longestSubarray(new int[]{1, 2, 3, 4}));
        assertEquals(3, solution.longestSubarray(new int[]{5, 5, 1, 5, 5, 5}));
        assertEquals(1, solution.longestSubarray(new int[]{2, 2, 2, 3}));
    }
}
