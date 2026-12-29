package com.jk.explore.problems.leetcode.p2016.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumIncreaseTest {

    private final MaximumIncrease solution = new MaximumIncrease();

    @Test
    void examples() {
        assertEquals(4, solution.maximumDifference(new int[]{7, 1, 5, 4}));
        assertEquals(-1, solution.maximumDifference(new int[]{9, 4, 3, 2}));
        assertEquals(9, solution.maximumDifference(new int[]{1, 5, 2, 10}));
        assertEquals(-1, solution.maximumDifference(new int[]{3, 3}));
    }
}
