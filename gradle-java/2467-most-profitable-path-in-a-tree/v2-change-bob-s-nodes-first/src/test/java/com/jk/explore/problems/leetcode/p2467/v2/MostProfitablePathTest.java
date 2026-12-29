package com.jk.explore.problems.leetcode.p2467.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MostProfitablePathTest {

    private final MostProfitablePath solution = new MostProfitablePath();

    @Test
    void examples() {
        assertEquals(6, solution.mostProfitablePath(new int[][]{{0, 1}, {1, 2}, {1, 3}, {3, 4}}, 3, new int[]{-2, 4, 2, -4, 6}));
        assertEquals(-7280, solution.mostProfitablePath(new int[][]{{0, 1}}, 1, new int[]{-7280, 2350}));
        assertEquals(14, solution.mostProfitablePath(new int[][]{{0, 1}, {1, 2}, {0, 3}}, 2, new int[]{4, 20, 6, 2}));
    }
}
