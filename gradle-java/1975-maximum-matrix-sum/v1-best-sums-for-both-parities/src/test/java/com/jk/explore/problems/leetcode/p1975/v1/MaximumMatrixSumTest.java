package com.jk.explore.problems.leetcode.p1975.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumMatrixSumTest {

    private final MaximumMatrixSum solution = new MaximumMatrixSum();

    @Test
    void examples() {
        assertEquals(4L, solution.maxMatrixSum(new int[][]{{1, -1}, {-1, 1}}));
        assertEquals(16L, solution.maxMatrixSum(new int[][]{{1, 2, 3}, {-1, -2, -3}, {1, 2, 3}}));
        assertEquals(6L, solution.maxMatrixSum(new int[][]{{-1, 0}, {2, 3}}));
    }
}
