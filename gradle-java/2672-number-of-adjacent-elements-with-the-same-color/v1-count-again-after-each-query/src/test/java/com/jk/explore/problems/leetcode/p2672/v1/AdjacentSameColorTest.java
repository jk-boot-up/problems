package com.jk.explore.problems.leetcode.p2672.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class AdjacentSameColorTest {

    private final AdjacentSameColor solution = new AdjacentSameColor();

    @Test
    void examples() {
        assertArrayEquals(new int[]{0, 1, 1, 0, 2}, solution.colorTheArray(4, new int[][]{{0, 2}, {1, 2}, {3, 1}, {1, 1}, {2, 1}}));
        assertArrayEquals(new int[]{0}, solution.colorTheArray(1, new int[][]{{0, 100000}}));
        assertArrayEquals(new int[]{0, 1, 1}, solution.colorTheArray(2, new int[][]{{0, 3}, {1, 3}, {1, 3}}));
    }
}
