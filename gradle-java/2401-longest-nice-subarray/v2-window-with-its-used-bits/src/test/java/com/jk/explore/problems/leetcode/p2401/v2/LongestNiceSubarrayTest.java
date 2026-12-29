package com.jk.explore.problems.leetcode.p2401.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LongestNiceSubarrayTest {

    private final LongestNiceSubarray solution = new LongestNiceSubarray();

    @Test
    void examples() {
        assertEquals(3, solution.longestNiceSubarray(new int[]{1, 3, 8, 48, 10}));
        assertEquals(1, solution.longestNiceSubarray(new int[]{3, 1, 5, 11, 13}));
        assertEquals(4, solution.longestNiceSubarray(new int[]{8, 1, 2, 4, 7}));
    }
}
