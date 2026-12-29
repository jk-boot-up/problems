package com.jk.explore.problems.leetcode.p1353.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaxEventsAttendedTest {

    private final MaxEventsAttended solution = new MaxEventsAttended();

    @Test
    void examples() {
        assertEquals(3, solution.maxEvents(new int[][]{{1, 2}, {2, 3}, {3, 4}}));
        assertEquals(4, solution.maxEvents(new int[][]{{1, 2}, {2, 3}, {3, 4}, {1, 2}}));
        assertEquals(4, solution.maxEvents(new int[][]{{1, 4}, {4, 4}, {2, 2}, {3, 4}, {1, 1}}));
        assertEquals(1, solution.maxEvents(new int[][]{{5, 5}, {5, 5}}));
    }
}
