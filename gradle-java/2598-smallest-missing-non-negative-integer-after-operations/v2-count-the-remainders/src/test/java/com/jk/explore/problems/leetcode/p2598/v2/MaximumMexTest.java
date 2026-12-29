package com.jk.explore.problems.leetcode.p2598.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumMexTest {

    private final MaximumMex solution = new MaximumMex();

    @Test
    void examples() {
        assertEquals(4, solution.findSmallestInteger(new int[]{1, -10, 7, 13, 6, 8}, 5));
        assertEquals(2, solution.findSmallestInteger(new int[]{1, -10, 7, 13, 6, 8}, 7));
        assertEquals(3, solution.findSmallestInteger(new int[]{5, 5, 5}, 1));
        assertEquals(0, solution.findSmallestInteger(new int[]{1}, 2));
    }
}
