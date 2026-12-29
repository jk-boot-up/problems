package com.jk.explore.problems.leetcode.p1723.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class FinishAllJobsTest {

    private final FinishAllJobs solution = new FinishAllJobs();

    @Test
    void examples() {
        assertEquals(3, solution.minimumTimeRequired(new int[]{3, 2, 3}, 3));
        assertEquals(11, solution.minimumTimeRequired(new int[]{1, 2, 4, 7, 8}, 2));
        assertEquals(10, solution.minimumTimeRequired(new int[]{10}, 1));
        assertEquals(12, solution.minimumTimeRequired(new int[]{5, 5, 4, 4, 4}, 2));
    }
}
