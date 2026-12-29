package com.jk.explore.problems.leetcode.p0805.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SplitSameAverageTest {

    private final SplitSameAverage solution = new SplitSameAverage();

    @Test
    void examples() {
        assertTrue(solution.splitArraySameAverage(new int[]{1, 2, 3, 4, 5, 6, 7, 8}));
        assertFalse(solution.splitArraySameAverage(new int[]{3, 1}));
        assertFalse(solution.splitArraySameAverage(new int[]{5}));
        assertTrue(solution.splitArraySameAverage(new int[]{5, 3, 11, 19, 2}));
        assertFalse(solution.splitArraySameAverage(new int[]{0, 0, 1}));
        assertTrue(solution.splitArraySameAverage(new int[]{0, 0}));
    }
}
