package com.jk.explore.problems.leetcode.p1749.v3;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumAbsoluteSumTest {

    private final MaximumAbsoluteSum solution = new MaximumAbsoluteSum();

    @Test
    void examples() {
        assertEquals(5, solution.maxAbsoluteSum(new int[]{1, -3, 2, 3, -4}));
        assertEquals(8, solution.maxAbsoluteSum(new int[]{2, -5, 1, -4, 3, -2}));
        assertEquals(0, solution.maxAbsoluteSum(new int[]{0}));
        assertEquals(3, solution.maxAbsoluteSum(new int[]{-1, -2}));
    }
}
