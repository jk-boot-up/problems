package com.jk.explore.problems.leetcode.p2044.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumOrSubsetsTest {

    private final MaximumOrSubsets solution = new MaximumOrSubsets();

    @Test
    void examples() {
        assertEquals(2, solution.countMaxOrSubsets(new int[]{3, 1}));
        assertEquals(7, solution.countMaxOrSubsets(new int[]{2, 2, 2}));
        assertEquals(6, solution.countMaxOrSubsets(new int[]{3, 2, 1, 5}));
        assertEquals(1, solution.countMaxOrSubsets(new int[]{4}));
    }
}
