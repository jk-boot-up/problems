package com.jk.explore.problems.leetcode.p1863.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SubsetXorTotalsTest {

    private final SubsetXorTotals solution = new SubsetXorTotals();

    @Test
    void examples() {
        assertEquals(6, solution.subsetXORSum(new int[]{1, 3}));
        assertEquals(28, solution.subsetXORSum(new int[]{5, 1, 6}));
        assertEquals(480, solution.subsetXORSum(new int[]{3, 4, 5, 6, 7, 8}));
        assertEquals(7, solution.subsetXORSum(new int[]{7}));
    }
}
