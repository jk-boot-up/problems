package com.jk.explore.problems.leetcode.p0766.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ToeplitzMatrixTest {

    private final ToeplitzMatrix solution = new ToeplitzMatrix();

    @Test
    void examples() {
        assertTrue(solution.isToeplitzMatrix(new int[][]{{1, 2, 3, 4}, {5, 1, 2, 3}, {9, 5, 1, 2}}));
        assertFalse(solution.isToeplitzMatrix(new int[][]{{1, 2}, {2, 2}}));
        assertTrue(solution.isToeplitzMatrix(new int[][]{{7}}));
    }
}
