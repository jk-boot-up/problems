package com.jk.explore.problems.leetcode.p2615.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SumOfDistancesTest {

    private final SumOfDistances solution = new SumOfDistances();

    @Test
    void examples() {
        assertArrayEquals(new long[]{5, 0, 3, 4, 0}, solution.distance(new int[]{1, 3, 1, 1, 2}));
        assertArrayEquals(new long[]{0, 0, 0}, solution.distance(new int[]{0, 5, 3}));
        assertArrayEquals(new long[]{3, 2, 3}, solution.distance(new int[]{4, 4, 4}));
    }
}
