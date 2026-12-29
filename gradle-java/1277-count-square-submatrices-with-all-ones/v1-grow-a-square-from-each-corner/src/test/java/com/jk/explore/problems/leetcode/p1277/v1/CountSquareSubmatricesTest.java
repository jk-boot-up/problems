package com.jk.explore.problems.leetcode.p1277.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CountSquareSubmatricesTest {

    private final CountSquareSubmatrices solution = new CountSquareSubmatrices();

    @Test
    void examples() {
        assertEquals(15, solution.countSquares(new int[][]{{0, 1, 1, 1}, {1, 1, 1, 1}, {0, 1, 1, 1}}));
        assertEquals(7, solution.countSquares(new int[][]{{1, 0, 1}, {1, 1, 0}, {1, 1, 0}}));
        assertEquals(0, solution.countSquares(new int[][]{{0}}));
        assertEquals(5, solution.countSquares(new int[][]{{1, 1}, {1, 1}}));
    }
}
