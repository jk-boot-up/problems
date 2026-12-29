package com.jk.explore.problems.leetcode.p1664.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class WaysToMakeFairTest {

    private final WaysToMakeFair solution = new WaysToMakeFair();

    @Test
    void examples() {
        assertEquals(1, solution.waysToMakeFair(new int[]{2, 1, 6, 4}));
        assertEquals(3, solution.waysToMakeFair(new int[]{1, 1, 1}));
        assertEquals(0, solution.waysToMakeFair(new int[]{1, 2, 3}));
        assertEquals(1, solution.waysToMakeFair(new int[]{5}));
    }
}
