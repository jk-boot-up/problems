package com.jk.explore.problems.leetcode.p0827.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MakingALargeIslandTest {

    private final MakingALargeIsland solution = new MakingALargeIsland();

    @Test
    void examples() {
        assertEquals(3, solution.largestIsland(new int[][]{{1, 0}, {0, 1}}));
        assertEquals(4, solution.largestIsland(new int[][]{{1, 1}, {1, 0}}));
        assertEquals(4, solution.largestIsland(new int[][]{{1, 1}, {1, 1}}));
        assertEquals(1, solution.largestIsland(new int[][]{{0}}));
        assertEquals(6, solution.largestIsland(new int[][]{{1, 1, 0}, {1, 0, 1}, {0, 1, 0}}));
    }
}
