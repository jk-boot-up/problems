package com.jk.explore.problems.leetcode.p1266.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class VisitAllPointsTest {

    private final VisitAllPoints solution = new VisitAllPoints();

    @Test
    void examples() {
        assertEquals(7, solution.minTimeToVisitAllPoints(new int[][]{{1, 1}, {3, 4}, {-1, 0}}));
        assertEquals(5, solution.minTimeToVisitAllPoints(new int[][]{{3, 2}, {-2, 2}}));
        assertEquals(0, solution.minTimeToVisitAllPoints(new int[][]{{4, 4}}));
    }
}
