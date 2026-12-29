package com.jk.explore.problems.leetcode.p0718.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LongestRepeatedSubarrayTest {

    private final LongestRepeatedSubarray solution = new LongestRepeatedSubarray();

    @Test
    void examples() {
        assertEquals(3, solution.findLength(new int[]{1, 2, 3, 2, 1}, new int[]{3, 2, 1, 4, 7}));
        assertEquals(5, solution.findLength(new int[]{0, 0, 0, 0, 0}, new int[]{0, 0, 0, 0, 0}));
        assertEquals(0, solution.findLength(new int[]{1}, new int[]{2}));
        assertEquals(2, solution.findLength(new int[]{0, 1, 1, 1, 1}, new int[]{1, 0, 1, 0, 1}));
    }
}
