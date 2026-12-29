package com.jk.explore.problems.leetcode.p1005.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SumAfterNegationsTest {

    private final SumAfterNegations solution = new SumAfterNegations();

    @Test
    void examples() {
        assertEquals(5, solution.largestSumAfterKNegations(new int[]{4, 2, 3}, 1));
        assertEquals(6, solution.largestSumAfterKNegations(new int[]{3, -1, 0, 2}, 3));
        assertEquals(13, solution.largestSumAfterKNegations(new int[]{2, -3, -1, 5, -4}, 2));
        assertEquals(3, solution.largestSumAfterKNegations(new int[]{-2, -3, 2}, 3));
    }
}
