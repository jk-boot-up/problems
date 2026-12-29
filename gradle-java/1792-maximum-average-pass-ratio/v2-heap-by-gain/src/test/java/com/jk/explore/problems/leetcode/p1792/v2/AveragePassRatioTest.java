package com.jk.explore.problems.leetcode.p1792.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class AveragePassRatioTest {

    private final AveragePassRatio solution = new AveragePassRatio();

    @Test
    void examples() {
        assertEquals(0.78333, solution.maxAverageRatio(new int[][]{{1, 2}, {3, 5}, {2, 2}}, 2), 1e-5);
        assertEquals(0.53485, solution.maxAverageRatio(new int[][]{{2, 4}, {3, 9}, {4, 5}, {2, 10}}, 4), 1e-5);
        assertEquals(1.0, solution.maxAverageRatio(new int[][]{{3, 3}}, 5), 1e-5);
    }
}
