package com.jk.explore.problems.leetcode.p3356.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ZeroArrayTwoTest {

    private final ZeroArrayTwo solution = new ZeroArrayTwo();

    @Test
    void examples() {
        assertEquals(2, solution.minZeroArray(new int[]{2, 0, 2}, new int[][]{{0, 2, 1}, {0, 2, 1}, {1, 1, 3}}));
        assertEquals(-1, solution.minZeroArray(new int[]{4, 3, 2, 1}, new int[][]{{1, 3, 2}, {0, 2, 1}}));
        assertEquals(0, solution.minZeroArray(new int[]{0, 0}, new int[][]{{0, 1, 1}}));
        assertEquals(3, solution.minZeroArray(new int[]{0, 8}, new int[][]{{0, 1, 4}, {0, 0, 5}, {1, 1, 4}}));
    }
}
