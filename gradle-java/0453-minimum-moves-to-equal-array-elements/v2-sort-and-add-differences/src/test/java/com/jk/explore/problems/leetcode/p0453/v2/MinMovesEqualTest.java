package com.jk.explore.problems.leetcode.p0453.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinMovesEqualTest {

    private final MinMovesEqual solution = new MinMovesEqual();

    @Test
    void examples() {
        assertEquals(3, solution.minMoves(new int[]{1, 2, 3}));
        assertEquals(0, solution.minMoves(new int[]{1, 1, 1}));
        assertEquals(5, solution.minMoves(new int[]{-2, 3}));
        assertEquals(7, solution.minMoves(new int[]{1, 2, 5, 3}));
    }
}
