package com.jk.explore.problems.leetcode.p0885.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SpiralWalkTest {

    private final SpiralWalk solution = new SpiralWalk();

    @Test
    void examples() {
        assertArrayEquals(new int[][]{{0, 0}, {0, 1}, {0, 2}, {0, 3}}, solution.spiralMatrixIII(1, 4, 0, 0));
        assertArrayEquals(new int[][]{{0, 0}}, solution.spiralMatrixIII(1, 1, 0, 0));
        assertArrayEquals(new int[][]{{1, 1}, {1, 2}, {2, 2}, {2, 1}, {2, 0}, {1, 0}, {0, 0}, {0, 1}, {0, 2}}, solution.spiralMatrixIII(3, 3, 1, 1));
        assertEquals(30, solution.spiralMatrixIII(5, 6, 1, 4).length);
        assertArrayEquals(new int[]{0, 0}, solution.spiralMatrixIII(5, 6, 1, 4)[29]);
    }
}
