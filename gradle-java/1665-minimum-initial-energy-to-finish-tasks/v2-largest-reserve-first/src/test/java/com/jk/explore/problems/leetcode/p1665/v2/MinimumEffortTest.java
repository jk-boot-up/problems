package com.jk.explore.problems.leetcode.p1665.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinimumEffortTest {

    private final MinimumEffort solution = new MinimumEffort();

    @Test
    void examples() {
        assertEquals(8, solution.minimumEffort(new int[][]{{1, 2}, {2, 4}, {4, 8}}));
        assertEquals(32, solution.minimumEffort(new int[][]{{1, 3}, {2, 4}, {10, 11}, {10, 12}, {8, 9}}));
        assertEquals(27, solution.minimumEffort(new int[][]{{1, 7}, {2, 8}, {3, 9}, {4, 10}, {5, 11}, {6, 12}}));
    }
}
