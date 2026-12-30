package com.jk.explore.problems.leetcode.p1610.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class MaxVisiblePointsTest {

    private final MaxVisiblePoints solution = new MaxVisiblePoints();

    @Test
    void examples() {
        assertEquals(3, solution.visiblePoints(List.of(List.of(2, 1), List.of(2, 2), List.of(3, 3)), 90, List.of(1, 1)));
        assertEquals(4, solution.visiblePoints(List.of(List.of(2, 1), List.of(2, 2), List.of(3, 4), List.of(1, 1)), 90, List.of(1, 1)));
        assertEquals(1, solution.visiblePoints(List.of(List.of(1, 0), List.of(2, 1)), 13, List.of(1, 1)));
        assertEquals(2, solution.visiblePoints(List.of(List.of(0, 1), List.of(0, 0)), 60, List.of(1, 1)));
    }
}
