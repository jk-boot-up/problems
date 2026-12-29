package com.jk.explore.problems.leetcode.p1878.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BiggestRhombusSumsTest {

    private final BiggestRhombusSums solution = new BiggestRhombusSums();

    @Test
    void examples() {
        assertArrayEquals(new int[]{228, 216, 211}, solution.getBiggestThree(new int[][]{{3, 4, 5, 1, 3}, {3, 3, 4, 2, 3}, {20, 30, 200, 40, 10}, {1, 5, 5, 4, 1}, {4, 3, 2, 2, 5}}));
        assertArrayEquals(new int[]{20, 9, 8}, solution.getBiggestThree(new int[][]{{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}));
        assertArrayEquals(new int[]{7}, solution.getBiggestThree(new int[][]{{7, 7, 7}}));
    }
}
