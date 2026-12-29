package com.jk.explore.problems.leetcode.p1458.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaxDotProductTest {

    private final MaxDotProduct solution = new MaxDotProduct();

    @Test
    void examples() {
        assertEquals(18, solution.maxDotProduct(new int[]{2, 1, -2, 5}, new int[]{3, 0, -6}));
        assertEquals(21, solution.maxDotProduct(new int[]{3, -2}, new int[]{2, -6, 7}));
        assertEquals(-1, solution.maxDotProduct(new int[]{-1, -1}, new int[]{1, 1}));
    }
}
