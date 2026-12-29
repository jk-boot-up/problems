package com.jk.explore.problems.leetcode.p2946.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CyclicShiftsTest {

    private final CyclicShifts solution = new CyclicShifts();

    @Test
    void examples() {
        assertFalse(solution.areSimilar(new int[][]{{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}, 4));
        assertTrue(solution.areSimilar(new int[][]{{1, 2, 1, 2}, {5, 5, 5, 5}, {6, 3, 6, 3}}, 2));
        assertTrue(solution.areSimilar(new int[][]{{2, 2}, {2, 2}}, 3));
        assertTrue(solution.areSimilar(new int[][]{{1, 2, 3}}, 3));
    }
}
