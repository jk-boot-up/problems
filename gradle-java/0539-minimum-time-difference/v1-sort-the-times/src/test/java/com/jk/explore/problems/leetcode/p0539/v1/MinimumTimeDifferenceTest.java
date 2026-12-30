package com.jk.explore.problems.leetcode.p0539.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class MinimumTimeDifferenceTest {

    private final MinimumTimeDifference solution = new MinimumTimeDifference();

    @Test
    void examples() {
        assertEquals(1, solution.findMinDifference(List.of("23:59","00:00")));
        assertEquals(0, solution.findMinDifference(List.of("00:00","23:59","00:00")));
        assertEquals(147, solution.findMinDifference(List.of("05:31","22:08","00:35")));
        assertEquals(720, solution.findMinDifference(List.of("12:00","00:00")));
    }
}
