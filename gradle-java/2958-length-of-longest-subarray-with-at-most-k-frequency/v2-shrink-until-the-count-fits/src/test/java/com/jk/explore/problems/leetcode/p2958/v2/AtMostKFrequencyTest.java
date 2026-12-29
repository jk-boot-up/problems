package com.jk.explore.problems.leetcode.p2958.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class AtMostKFrequencyTest {

    private final AtMostKFrequency solution = new AtMostKFrequency();

    @Test
    void examples() {
        assertEquals(6, solution.maxSubarrayLength(new int[]{1, 2, 3, 1, 2, 3, 1, 2}, 2));
        assertEquals(2, solution.maxSubarrayLength(new int[]{1, 2, 1, 2, 1, 2, 1, 2}, 1));
        assertEquals(4, solution.maxSubarrayLength(new int[]{5, 5, 5, 5, 5, 5, 5}, 4));
    }
}
