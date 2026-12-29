package com.jk.explore.problems.leetcode.p0867.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class TransposeMatrixTest {

    private final TransposeMatrix solution = new TransposeMatrix();

    @Test
    void examples() {
        assertArrayEquals(new int[][]{{1, 4, 7}, {2, 5, 8}, {3, 6, 9}}, solution.transpose(new int[][]{{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}));
        assertArrayEquals(new int[][]{{1, 4}, {2, 5}, {3, 6}}, solution.transpose(new int[][]{{1, 2, 3}, {4, 5, 6}}));
        assertArrayEquals(new int[][]{{7}}, solution.transpose(new int[][]{{7}}));
    }
}
