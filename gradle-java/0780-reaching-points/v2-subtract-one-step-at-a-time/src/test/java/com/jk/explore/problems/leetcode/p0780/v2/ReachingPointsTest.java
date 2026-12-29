package com.jk.explore.problems.leetcode.p0780.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ReachingPointsTest {

    private final ReachingPoints solution = new ReachingPoints();

    @Test
    void examples() {
        assertTrue(solution.reachingPoints(1, 1, 3, 5));
        assertFalse(solution.reachingPoints(1, 1, 2, 2));
        assertTrue(solution.reachingPoints(1, 1, 1, 1));
        assertTrue(solution.reachingPoints(3, 3, 12, 9));
        assertFalse(solution.reachingPoints(9, 5, 12, 8));
        assertTrue(solution.reachingPoints(1, 2, 999, 2));
    }
}
