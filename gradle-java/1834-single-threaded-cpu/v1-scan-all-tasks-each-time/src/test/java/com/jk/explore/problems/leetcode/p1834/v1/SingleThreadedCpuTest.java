package com.jk.explore.problems.leetcode.p1834.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SingleThreadedCpuTest {

    private final SingleThreadedCpu solution = new SingleThreadedCpu();

    @Test
    void examples() {
        assertArrayEquals(new int[]{0, 2, 3, 1}, solution.getOrder(new int[][]{{1, 2}, {2, 4}, {3, 2}, {4, 1}}));
        assertArrayEquals(new int[]{4, 3, 2, 0, 1}, solution.getOrder(new int[][]{{7, 10}, {7, 12}, {7, 5}, {7, 4}, {7, 2}}));
        assertArrayEquals(new int[]{1, 0}, solution.getOrder(new int[][]{{20, 1}, {1, 2}}));
    }
}
