package com.jk.explore.problems.leetcode.p1235.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class JobSchedulingTest {

    private final JobScheduling solution = new JobScheduling();

    @Test
    void examples() {
        assertEquals(120, solution.jobScheduling(new int[]{1, 2, 3, 3}, new int[]{3, 4, 5, 6}, new int[]{50, 10, 40, 70}));
        assertEquals(150, solution.jobScheduling(new int[]{1, 2, 3, 4, 6}, new int[]{3, 5, 10, 6, 9}, new int[]{20, 20, 100, 70, 60}));
        assertEquals(6, solution.jobScheduling(new int[]{1, 1, 1}, new int[]{2, 3, 4}, new int[]{5, 6, 4}));
        assertEquals(7, solution.jobScheduling(new int[]{1}, new int[]{9}, new int[]{7}));
    }
}
