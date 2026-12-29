package com.jk.explore.problems.leetcode.p2360.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LongestCycleTest {

    private final LongestCycle solution = new LongestCycle();

    @Test
    void examples() {
        assertEquals(3, solution.longestCycle(new int[]{3, 3, 4, 2, 3}));
        assertEquals(-1, solution.longestCycle(new int[]{2, -1, 3, 1}));
        assertEquals(4, solution.longestCycle(new int[]{1, 0, 3, 4, 5, 2}));
    }
}
