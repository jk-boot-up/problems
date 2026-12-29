package com.jk.explore.problems.leetcode.p0164.v3;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumGapTest {

    private final MaximumGap solution = new MaximumGap();

    @Test
    void examples() {
        assertEquals(3, solution.maximumGap(new int[]{3, 6, 9, 1}));
        assertEquals(0, solution.maximumGap(new int[]{10}));
        assertEquals(0, solution.maximumGap(new int[]{5, 5, 5}));
        assertEquals(999999999, solution.maximumGap(new int[]{1, 1000000000}));
        assertEquals(9, solution.maximumGap(new int[]{15, 1, 24, 3, 6, 2}));
    }
}
