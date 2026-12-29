package com.jk.explore.problems.leetcode.p0480.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SlidingWindowMedianTest {

    private final SlidingWindowMedian solution = new SlidingWindowMedian();

    @Test
    void examples() {
        assertArrayEquals(new double[]{1, -1, -1, 3, 5, 6}, solution.medianSlidingWindow(new int[]{1, 3, -1, -3, 5, 3, 6, 7}, 3), 1e-5);
        assertArrayEquals(new double[]{2, 3, 3, 3, 2, 3, 2}, solution.medianSlidingWindow(new int[]{1, 2, 3, 4, 2, 3, 1, 4, 2}, 3), 1e-5);
        assertArrayEquals(new double[]{2147483647.0}, solution.medianSlidingWindow(new int[]{2147483647, 2147483647}, 2), 1e-5);
        assertArrayEquals(new double[]{1.5, 2.5, 3.5}, solution.medianSlidingWindow(new int[]{1, 2, 3, 4}, 2), 1e-5);
        assertArrayEquals(new double[]{5, 1, 9}, solution.medianSlidingWindow(new int[]{5, 1, 9}, 1), 1e-5);
    }
}
