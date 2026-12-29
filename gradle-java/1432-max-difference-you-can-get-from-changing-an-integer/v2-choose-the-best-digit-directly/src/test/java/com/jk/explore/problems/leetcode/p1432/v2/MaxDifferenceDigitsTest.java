package com.jk.explore.problems.leetcode.p1432.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaxDifferenceDigitsTest {

    private final MaxDifferenceDigits solution = new MaxDifferenceDigits();

    @Test
    void examples() {
        assertEquals(888, solution.maxDiff(555));
        assertEquals(8, solution.maxDiff(9));
        assertEquals(820000, solution.maxDiff(123456));
        assertEquals(80000, solution.maxDiff(10000));
        assertEquals(8700, solution.maxDiff(9288));
    }
}
