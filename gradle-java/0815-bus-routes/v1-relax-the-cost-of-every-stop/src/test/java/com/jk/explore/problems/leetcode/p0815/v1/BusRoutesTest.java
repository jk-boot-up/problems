package com.jk.explore.problems.leetcode.p0815.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BusRoutesTest {

    private final BusRoutes solution = new BusRoutes();

    @Test
    void examples() {
        assertEquals(2, solution.numBusesToDestination(new int[][]{{1, 2, 7}, {3, 6, 7}}, 1, 6));
        assertEquals(-1, solution.numBusesToDestination(new int[][]{{7, 12}, {4, 5, 15}, {6}, {15, 19}, {9, 12, 13}}, 15, 12));
        assertEquals(0, solution.numBusesToDestination(new int[][]{{1, 2}}, 5, 5));
        assertEquals(3, solution.numBusesToDestination(new int[][]{{1, 2}, {2, 3}, {3, 4}}, 1, 4));
    }
}
