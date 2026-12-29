package com.jk.explore.problems.leetcode.p2104.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SumOfSubarrayRangesTest {

    private final SumOfSubarrayRanges solution = new SumOfSubarrayRanges();

    @Test
    void examples() {
        assertEquals(4L, solution.subArrayRanges(new int[]{1, 2, 3}));
        assertEquals(4L, solution.subArrayRanges(new int[]{1, 3, 3}));
        assertEquals(59L, solution.subArrayRanges(new int[]{4, -2, -3, 4, 1}));
        assertEquals(0L, solution.subArrayRanges(new int[]{7}));
    }
}
