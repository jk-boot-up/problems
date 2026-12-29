package com.jk.explore.problems.leetcode.p0862.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ShortestSubarrayAtLeastKTest {

    private final ShortestSubarrayAtLeastK solution = new ShortestSubarrayAtLeastK();

    @Test
    void examples() {
        assertEquals(1, solution.shortestSubarray(new int[]{1}, 1));
        assertEquals(-1, solution.shortestSubarray(new int[]{1, 2}, 4));
        assertEquals(3, solution.shortestSubarray(new int[]{2, -1, 2}, 3));
        assertEquals(2, solution.shortestSubarray(new int[]{84, -37, 32, 40, 95}, 135));
        assertEquals(3, solution.shortestSubarray(new int[]{84, -37, 32, 40, 95}, 167));
    }
}
