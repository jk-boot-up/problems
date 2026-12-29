package com.jk.explore.problems.leetcode.p1293.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ShortestPathObstaclesTest {

    private final ShortestPathObstacles solution = new ShortestPathObstacles();

    @Test
    void examples() {
        assertEquals(6, solution.shortestPath(new int[][]{{0, 0, 0}, {1, 1, 0}, {0, 0, 0}, {0, 1, 1}, {0, 0, 0}}, 1));
        assertEquals(-1, solution.shortestPath(new int[][]{{0, 1, 1}, {1, 1, 1}, {1, 0, 0}}, 1));
        assertEquals(0, solution.shortestPath(new int[][]{{0}}, 1));
        assertEquals(10, solution.shortestPath(new int[][]{{0, 0, 0}, {1, 1, 0}, {0, 0, 0}, {0, 1, 1}, {0, 0, 0}}, 0));
    }
}
