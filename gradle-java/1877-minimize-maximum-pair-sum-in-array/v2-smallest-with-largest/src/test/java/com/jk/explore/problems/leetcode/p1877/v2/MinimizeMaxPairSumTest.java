package com.jk.explore.problems.leetcode.p1877.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinimizeMaxPairSumTest {

    private final MinimizeMaxPairSum solution = new MinimizeMaxPairSum();

    @Test
    void examples() {
        assertEquals(7, solution.minPairSum(new int[]{3, 5, 2, 3}));
        assertEquals(8, solution.minPairSum(new int[]{3, 5, 4, 2, 4, 6}));
        assertEquals(2, solution.minPairSum(new int[]{1, 1}));
    }
}
