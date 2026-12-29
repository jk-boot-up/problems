package com.jk.explore.problems.leetcode.p0834.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SumOfDistancesTest {

    private final SumOfDistances solution = new SumOfDistances();

    @Test
    void examples() {
        assertArrayEquals(new int[]{8, 12, 6, 10, 10, 10}, solution.sumOfDistancesInTree(6, new int[][]{{0, 1}, {0, 2}, {2, 3}, {2, 4}, {2, 5}}));
        assertArrayEquals(new int[]{0}, solution.sumOfDistancesInTree(1, new int[][]{}));
        assertArrayEquals(new int[]{1, 1}, solution.sumOfDistancesInTree(2, new int[][]{{1, 0}}));
        assertArrayEquals(new int[]{4, 4, 6, 6}, solution.sumOfDistancesInTree(4, new int[][]{{0, 1}, {1, 2}, {0, 3}}));
    }
}
