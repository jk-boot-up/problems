package com.jk.explore.problems.leetcode.p0773.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SlidingPuzzleTest {

    private final SlidingPuzzle solution = new SlidingPuzzle();

    @Test
    void examples() {
        assertEquals(1, solution.slidingPuzzle(new int[][]{{1, 2, 3}, {4, 0, 5}}));
        assertEquals(-1, solution.slidingPuzzle(new int[][]{{1, 2, 3}, {5, 4, 0}}));
        assertEquals(5, solution.slidingPuzzle(new int[][]{{4, 1, 2}, {5, 0, 3}}));
        assertEquals(0, solution.slidingPuzzle(new int[][]{{1, 2, 3}, {4, 5, 0}}));
        assertEquals(14, solution.slidingPuzzle(new int[][]{{3, 2, 4}, {1, 5, 0}}));
    }
}
