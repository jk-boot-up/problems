package com.jk.explore.problems.leetcode.p0414.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ThirdMaximumTest {

    private final ThirdMaximum solution = new ThirdMaximum();

    @Test
    void examples() {
        assertEquals(1, solution.thirdMax(new int[]{3, 2, 1}));
        assertEquals(2, solution.thirdMax(new int[]{1, 2}));
        assertEquals(1, solution.thirdMax(new int[]{2, 2, 3, 1}));
        assertEquals(Integer.MIN_VALUE, solution.thirdMax(new int[]{1, 2, Integer.MIN_VALUE}));
    }
}
