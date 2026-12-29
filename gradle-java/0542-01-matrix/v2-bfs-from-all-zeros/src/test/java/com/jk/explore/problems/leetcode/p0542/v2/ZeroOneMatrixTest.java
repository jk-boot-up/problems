package com.jk.explore.problems.leetcode.p0542.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ZeroOneMatrixTest {

    private final ZeroOneMatrix solution = new ZeroOneMatrix();

    @Test
    void examples() {
        assertArrayEquals(new int[][]{{0, 0, 0}, {0, 1, 0}, {0, 0, 0}}, solution.updateMatrix(new int[][]{{0, 0, 0}, {0, 1, 0}, {0, 0, 0}}));
        assertArrayEquals(new int[][]{{0, 0, 0}, {0, 1, 0}, {1, 2, 1}}, solution.updateMatrix(new int[][]{{0, 0, 0}, {0, 1, 0}, {1, 1, 1}}));
        assertArrayEquals(new int[][]{{4, 3, 2, 1, 0}}, solution.updateMatrix(new int[][]{{1, 1, 1, 1, 0}}));
        assertArrayEquals(new int[][]{{2, 1, 2}, {1, 0, 1}, {2, 1, 2}}, solution.updateMatrix(new int[][]{{1, 1, 1}, {1, 0, 1}, {1, 1, 1}}));
    }
}
