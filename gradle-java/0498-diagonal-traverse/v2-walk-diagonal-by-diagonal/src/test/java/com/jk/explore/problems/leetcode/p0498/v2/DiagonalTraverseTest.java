package com.jk.explore.problems.leetcode.p0498.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DiagonalTraverseTest {

    private final DiagonalTraverse solution = new DiagonalTraverse();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, 2, 4, 7, 5, 3, 6, 8, 9}, solution.findDiagonalOrder(new int[][]{{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}));
        assertArrayEquals(new int[]{1, 2, 3, 4}, solution.findDiagonalOrder(new int[][]{{1, 2}, {3, 4}}));
        assertArrayEquals(new int[]{1, 2, 3}, solution.findDiagonalOrder(new int[][]{{1, 2, 3}}));
        assertArrayEquals(new int[]{1, 2, 3}, solution.findDiagonalOrder(new int[][]{{1}, {2}, {3}}));
    }
}
