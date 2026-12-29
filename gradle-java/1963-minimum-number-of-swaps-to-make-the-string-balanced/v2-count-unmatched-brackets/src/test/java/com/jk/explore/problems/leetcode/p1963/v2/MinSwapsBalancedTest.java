package com.jk.explore.problems.leetcode.p1963.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinSwapsBalancedTest {

    private final MinSwapsBalanced solution = new MinSwapsBalanced();

    @Test
    void examples() {
        assertEquals(1, solution.minSwaps("][]["));
        assertEquals(2, solution.minSwaps("]]][[["));
        assertEquals(0, solution.minSwaps("[]"));
        assertEquals(1, solution.minSwaps("]]][[[".substring(1, 5)));
    }
}
