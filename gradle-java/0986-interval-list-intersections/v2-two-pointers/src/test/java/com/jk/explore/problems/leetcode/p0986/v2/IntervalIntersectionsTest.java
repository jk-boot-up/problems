package com.jk.explore.problems.leetcode.p0986.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class IntervalIntersectionsTest {

    private final IntervalIntersections solution = new IntervalIntersections();

    @Test
    void examples() {
        assertArrayEquals(new int[][]{{1, 2}, {5, 5}, {8, 10}, {15, 23}, {24, 24}, {25, 25}}, solution.intervalIntersection(new int[][]{{0, 2}, {5, 10}, {13, 23}, {24, 25}}, new int[][]{{1, 5}, {8, 12}, {15, 24}, {25, 26}}));
        assertArrayEquals(new int[][]{}, solution.intervalIntersection(new int[][]{{1, 3}, {5, 9}}, new int[][]{}));
        assertArrayEquals(new int[][]{{3, 5}, {9, 10}}, solution.intervalIntersection(new int[][]{{1, 20}}, new int[][]{{3, 5}, {9, 10}}));
    }
}
