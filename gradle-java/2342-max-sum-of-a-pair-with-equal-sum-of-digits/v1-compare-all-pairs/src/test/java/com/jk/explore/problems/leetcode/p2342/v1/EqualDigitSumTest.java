package com.jk.explore.problems.leetcode.p2342.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class EqualDigitSumTest {

    private final EqualDigitSum solution = new EqualDigitSum();

    @Test
    void examples() {
        assertEquals(54, solution.maximumSum(new int[]{18, 43, 36, 13, 7}));
        assertEquals(-1, solution.maximumSum(new int[]{10, 12, 19, 14}));
        assertEquals(1999999998, solution.maximumSum(new int[]{999999999, 999999999}));
    }
}
