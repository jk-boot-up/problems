package com.jk.explore.problems.leetcode.p0934.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ShortestBridgeTest {

    private final ShortestBridge solution = new ShortestBridge();

    @Test
    void examples() {
        assertEquals(1, solution.shortestBridge(new int[][]{{0, 1}, {1, 0}}));
        assertEquals(2, solution.shortestBridge(new int[][]{{0, 1, 0}, {0, 0, 0}, {0, 0, 1}}));
        assertEquals(1, solution.shortestBridge(new int[][]{{1, 1, 1, 1, 1}, {1, 0, 0, 0, 1}, {1, 0, 1, 0, 1}, {1, 0, 0, 0, 1}, {1, 1, 1, 1, 1}}));
        assertEquals(3, solution.shortestBridge(new int[][]{{1, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 1, 0}, {0, 0, 1, 1}}));
    }
}
