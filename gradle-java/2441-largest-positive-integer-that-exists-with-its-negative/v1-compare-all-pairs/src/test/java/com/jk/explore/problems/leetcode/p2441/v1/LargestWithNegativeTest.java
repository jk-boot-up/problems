package com.jk.explore.problems.leetcode.p2441.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LargestWithNegativeTest {

    private final LargestWithNegative solution = new LargestWithNegative();

    @Test
    void examples() {
        assertEquals(3, solution.findMaxK(new int[]{-1, 2, -3, 3}));
        assertEquals(7, solution.findMaxK(new int[]{-1, 10, 6, 7, -7, 1}));
        assertEquals(-1, solution.findMaxK(new int[]{-10, 8, 6, 7, -2, -3}));
        assertEquals(1, solution.findMaxK(new int[]{1, 1, -1}));
    }
}
