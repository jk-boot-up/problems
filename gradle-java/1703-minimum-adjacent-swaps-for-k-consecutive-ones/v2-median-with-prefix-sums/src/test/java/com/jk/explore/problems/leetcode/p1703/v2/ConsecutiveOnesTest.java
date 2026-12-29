package com.jk.explore.problems.leetcode.p1703.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ConsecutiveOnesTest {

    private final ConsecutiveOnes solution = new ConsecutiveOnes();

    @Test
    void examples() {
        assertEquals(1, solution.minMoves(new int[]{1, 0, 0, 1, 0, 1}, 2));
        assertEquals(5, solution.minMoves(new int[]{1, 0, 0, 0, 0, 0, 1, 1}, 3));
        assertEquals(0, solution.minMoves(new int[]{1, 1, 0, 1}, 2));
        assertEquals(0, solution.minMoves(new int[]{0, 1}, 1));
        assertEquals(4, solution.minMoves(new int[]{1, 0, 1, 0, 1, 0, 1}, 4));
    }
}
