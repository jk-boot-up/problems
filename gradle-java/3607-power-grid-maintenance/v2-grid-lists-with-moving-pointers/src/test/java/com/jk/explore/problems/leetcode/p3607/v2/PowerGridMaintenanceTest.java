package com.jk.explore.problems.leetcode.p3607.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PowerGridMaintenanceTest {

    private final PowerGridMaintenance solution = new PowerGridMaintenance();

    @Test
    void examples() {
        assertArrayEquals(new int[]{3, 2, 3}, solution.processQueries(5, new int[][]{{1, 2}, {2, 3}, {3, 4}, {4, 5}}, new int[][]{{1, 3}, {2, 1}, {1, 1}, {2, 2}, {1, 2}}));
        assertArrayEquals(new int[]{1, -1}, solution.processQueries(3, new int[][]{}, new int[][]{{1, 1}, {2, 1}, {1, 1}}));
        assertArrayEquals(new int[]{4, 4, -1}, solution.processQueries(4, new int[][]{{1, 3}, {4, 2}}, new int[][]{{2, 2}, {1, 2}, {1, 4}, {2, 4}, {1, 2}}));
    }
}
