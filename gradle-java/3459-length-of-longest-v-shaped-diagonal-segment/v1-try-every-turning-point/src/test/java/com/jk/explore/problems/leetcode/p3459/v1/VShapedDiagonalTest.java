package com.jk.explore.problems.leetcode.p3459.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class VShapedDiagonalTest {

    private final VShapedDiagonal solution = new VShapedDiagonal();

    @Test
    void examples() {
        assertEquals(5, solution.lenOfVDiagonal(new int[][]{{2, 2, 1, 2, 2}, {2, 0, 2, 2, 0}, {2, 0, 1, 1, 0}, {1, 0, 2, 2, 2}, {2, 0, 0, 2, 2}}));
        assertEquals(4, solution.lenOfVDiagonal(new int[][]{{2, 2, 2, 2, 2}, {2, 0, 2, 2, 0}, {2, 0, 1, 1, 0}, {1, 0, 2, 2, 2}, {2, 0, 0, 2, 2}}));
        assertEquals(5, solution.lenOfVDiagonal(new int[][]{{1, 2, 2, 2, 2}, {2, 2, 2, 2, 0}, {2, 0, 0, 0, 0}, {0, 0, 2, 2, 2}, {2, 0, 0, 2, 0}}));
        assertEquals(1, solution.lenOfVDiagonal(new int[][]{{1}}));
        assertEquals(0, solution.lenOfVDiagonal(new int[][]{{2, 0}}));
    }
}
