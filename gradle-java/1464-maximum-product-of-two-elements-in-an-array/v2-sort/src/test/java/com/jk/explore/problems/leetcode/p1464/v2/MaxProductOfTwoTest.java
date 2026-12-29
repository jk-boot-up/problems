package com.jk.explore.problems.leetcode.p1464.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaxProductOfTwoTest {

    private final MaxProductOfTwo solution = new MaxProductOfTwo();

    @Test
    void examples() {
        assertEquals(12, solution.maxProduct(new int[]{3, 4, 5, 2}));
        assertEquals(16, solution.maxProduct(new int[]{1, 5, 4, 5}));
        assertEquals(12, solution.maxProduct(new int[]{3, 7}));
        assertEquals(0, solution.maxProduct(new int[]{1, 1}));
    }
}
