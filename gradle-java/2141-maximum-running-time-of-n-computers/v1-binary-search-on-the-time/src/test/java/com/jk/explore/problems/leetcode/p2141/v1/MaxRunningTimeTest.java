package com.jk.explore.problems.leetcode.p2141.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaxRunningTimeTest {

    private final MaxRunningTime solution = new MaxRunningTime();

    @Test
    void examples() {
        assertEquals(4L, solution.maxRunTime(2, new int[]{3, 3, 3}));
        assertEquals(2L, solution.maxRunTime(2, new int[]{1, 1, 1, 1}));
        assertEquals(8L, solution.maxRunTime(3, new int[]{10, 10, 3, 5}));
        assertEquals(43L, solution.maxRunTime(1, new int[]{10, 10, 3, 5, 15}));
        assertEquals(1000000000L, solution.maxRunTime(1, new int[]{1000000000}));
    }
}
