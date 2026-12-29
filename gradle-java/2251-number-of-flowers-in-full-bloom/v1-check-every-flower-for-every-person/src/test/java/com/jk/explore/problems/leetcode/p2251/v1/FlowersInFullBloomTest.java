package com.jk.explore.problems.leetcode.p2251.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class FlowersInFullBloomTest {

    private final FlowersInFullBloom solution = new FlowersInFullBloom();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, 2, 2, 2}, solution.fullBloomFlowers(new int[][]{{1, 6}, {3, 7}, {9, 12}, {4, 13}}, new int[]{2, 3, 7, 11}));
        assertArrayEquals(new int[]{2, 2, 1}, solution.fullBloomFlowers(new int[][]{{1, 10}, {3, 3}}, new int[]{3, 3, 2}));
        assertArrayEquals(new int[]{0, 1, 1, 0}, solution.fullBloomFlowers(new int[][]{{5, 6}}, new int[]{4, 5, 6, 7}));
    }
}
