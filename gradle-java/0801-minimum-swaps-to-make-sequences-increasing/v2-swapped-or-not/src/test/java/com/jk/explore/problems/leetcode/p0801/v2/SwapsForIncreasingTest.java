package com.jk.explore.problems.leetcode.p0801.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SwapsForIncreasingTest {

    private final SwapsForIncreasing solution = new SwapsForIncreasing();

    @Test
    void examples() {
        assertEquals(1, solution.minSwap(new int[]{1, 3, 5, 4}, new int[]{1, 2, 3, 7}));
        assertEquals(1, solution.minSwap(new int[]{0, 3, 5, 8, 9}, new int[]{2, 1, 4, 6, 9}));
        assertEquals(0, solution.minSwap(new int[]{1, 2}, new int[]{1, 2}));
    }
}
