package com.jk.explore.problems.leetcode.p2187.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinimumTripTimeTest {

    private final MinimumTripTime solution = new MinimumTripTime();

    @Test
    void examples() {
        assertEquals(3L, solution.minimumTime(new int[]{1, 2, 3}, 5));
        assertEquals(2L, solution.minimumTime(new int[]{2}, 1));
        assertEquals(1000000L, solution.minimumTime(new int[]{10000000, 1000}, 1000));
        assertEquals(25L, solution.minimumTime(new int[]{5, 10, 10}, 9));
    }
}
