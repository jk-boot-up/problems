package com.jk.explore.problems.leetcode.p1288.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CoveredIntervalsTest {

    private final CoveredIntervals solution = new CoveredIntervals();

    @Test
    void examples() {
        assertEquals(2, solution.removeCoveredIntervals(new int[][]{{1, 4}, {3, 6}, {2, 8}}));
        assertEquals(1, solution.removeCoveredIntervals(new int[][]{{1, 4}, {2, 3}}));
        assertEquals(1, solution.removeCoveredIntervals(new int[][]{{1, 2}, {1, 4}, {3, 4}}));
        assertEquals(2, solution.removeCoveredIntervals(new int[][]{{1, 3}, {3, 5}}));
    }
}
