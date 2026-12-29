package com.jk.explore.problems.leetcode.p2608.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ShortestCycleTest {

    private final ShortestCycle solution = new ShortestCycle();

    @Test
    void examples() {
        assertEquals(3, solution.findShortestCycle(7, new int[][]{{0, 1}, {1, 2}, {2, 0}, {3, 4}, {4, 5}, {5, 6}, {6, 3}}));
        assertEquals(-1, solution.findShortestCycle(4, new int[][]{{0, 1}, {0, 2}}));
        assertEquals(4, solution.findShortestCycle(6, new int[][]{{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}, {5, 0}, {1, 4}}));
    }
}
