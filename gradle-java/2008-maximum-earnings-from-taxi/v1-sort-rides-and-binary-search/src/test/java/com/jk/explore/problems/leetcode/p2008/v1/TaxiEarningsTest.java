package com.jk.explore.problems.leetcode.p2008.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class TaxiEarningsTest {

    private final TaxiEarnings solution = new TaxiEarnings();

    @Test
    void examples() {
        assertEquals(7L, solution.maxTaxiEarnings(5, new int[][]{{2, 5, 4}, {1, 5, 1}}));
        assertEquals(20L, solution.maxTaxiEarnings(20, new int[][]{{1, 6, 1}, {3, 10, 2}, {10, 12, 3}, {11, 12, 2}, {12, 15, 2}, {13, 18, 1}}));
        assertEquals(6L, solution.maxTaxiEarnings(4, new int[][]{{1, 2, 1}, {2, 4, 2}, {1, 4, 1}}));
    }
}
