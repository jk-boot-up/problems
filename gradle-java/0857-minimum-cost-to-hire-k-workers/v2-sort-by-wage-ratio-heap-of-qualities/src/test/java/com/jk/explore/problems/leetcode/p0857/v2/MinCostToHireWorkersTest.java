package com.jk.explore.problems.leetcode.p0857.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinCostToHireWorkersTest {

    private final MinCostToHireWorkers solution = new MinCostToHireWorkers();

    @Test
    void examples() {
        assertEquals(105.0, solution.mincostToHireWorkers(new int[]{10, 20, 5}, new int[]{70, 50, 30}, 2), 1e-5);
        assertEquals(30.66667, solution.mincostToHireWorkers(new int[]{3, 1, 10, 10, 1}, new int[]{4, 8, 2, 2, 7}, 3), 1e-5);
        assertEquals(7.0, solution.mincostToHireWorkers(new int[]{4}, new int[]{7}, 1), 1e-5);
    }
}
