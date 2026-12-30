package com.jk.explore.problems.leetcode.p2817.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class MinDifferenceWithDistanceTest {

    private final MinDifferenceWithDistance solution = new MinDifferenceWithDistance();

    @Test
    void examples() {
        assertEquals(0, solution.minAbsoluteDifference(List.of(4, 3, 2, 4), 2));
        assertEquals(1, solution.minAbsoluteDifference(List.of(5, 3, 2, 10, 15), 1));
        assertEquals(3, solution.minAbsoluteDifference(List.of(1, 2, 3, 4), 3));
        assertEquals(0, solution.minAbsoluteDifference(List.of(7), 0));
    }
}
