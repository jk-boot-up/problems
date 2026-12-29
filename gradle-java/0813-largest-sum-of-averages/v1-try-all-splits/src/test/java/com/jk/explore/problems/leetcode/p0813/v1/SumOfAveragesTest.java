package com.jk.explore.problems.leetcode.p0813.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SumOfAveragesTest {

    private final SumOfAverages solution = new SumOfAverages();

    @Test
    void examples() {
        assertEquals(20.0, solution.largestSumOfAverages(new int[]{9, 1, 2, 3, 9}, 3), 1e-6);
        assertEquals(20.5, solution.largestSumOfAverages(new int[]{1, 2, 3, 4, 5, 6, 7}, 4), 1e-6);
        assertEquals(4.0, solution.largestSumOfAverages(new int[]{4}, 1), 1e-6);
    }
}
