package com.jk.explore.problems.leetcode.p0840.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MagicSquaresTest {

    private final MagicSquares solution = new MagicSquares();

    @Test
    void examples() {
        assertEquals(1, solution.numMagicSquaresInside(new int[][]{{4, 3, 8, 4}, {9, 5, 1, 9}, {2, 7, 6, 2}}));
        assertEquals(0, solution.numMagicSquaresInside(new int[][]{{8}}));
        assertEquals(0, solution.numMagicSquaresInside(new int[][]{{5, 5, 5}, {5, 5, 5}, {5, 5, 5}}));
        assertEquals(1, solution.numMagicSquaresInside(new int[][]{{8, 1, 6}, {3, 5, 7}, {4, 9, 2}}));
        assertEquals(0, solution.numMagicSquaresInside(new int[][]{{1, 8, 3}, {6, 5, 4}, {7, 2, 9}}));
    }
}
