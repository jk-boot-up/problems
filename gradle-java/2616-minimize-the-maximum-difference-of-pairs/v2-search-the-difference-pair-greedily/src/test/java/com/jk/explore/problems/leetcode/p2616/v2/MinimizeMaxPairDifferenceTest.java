package com.jk.explore.problems.leetcode.p2616.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinimizeMaxPairDifferenceTest {

    private final MinimizeMaxPairDifference solution = new MinimizeMaxPairDifference();

    @Test
    void examples() {
        assertEquals(1, solution.minimizeMax(new int[]{10, 1, 2, 7, 1, 3}, 2));
        assertEquals(0, solution.minimizeMax(new int[]{4, 2, 1, 2}, 1));
        assertEquals(0, solution.minimizeMax(new int[]{1, 5}, 0));
        assertEquals(3, solution.minimizeMax(new int[]{10, 1, 2, 7, 1, 3}, 3));
    }
}
