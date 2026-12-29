package com.jk.explore.problems.leetcode.p0983.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinCostForTicketsTest {

    private final MinCostForTickets solution = new MinCostForTickets();

    @Test
    void examples() {
        assertEquals(11, solution.mincostTickets(new int[]{1, 4, 6, 7, 8, 20}, new int[]{2, 7, 15}));
        assertEquals(17, solution.mincostTickets(new int[]{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 30, 31}, new int[]{2, 7, 15}));
        assertEquals(2, solution.mincostTickets(new int[]{5}, new int[]{2, 7, 15}));
        assertEquals(2, solution.mincostTickets(new int[]{1, 2, 3, 300}, new int[]{9, 2, 1}));
    }
}
