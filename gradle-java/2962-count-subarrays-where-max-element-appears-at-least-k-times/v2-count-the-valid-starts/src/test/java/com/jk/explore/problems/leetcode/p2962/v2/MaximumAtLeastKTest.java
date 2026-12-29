package com.jk.explore.problems.leetcode.p2962.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaximumAtLeastKTest {

    private final MaximumAtLeastK solution = new MaximumAtLeastK();

    @Test
    void examples() {
        assertEquals(6L, solution.countSubarrays(new int[]{1, 3, 2, 3, 3}, 2));
        assertEquals(0L, solution.countSubarrays(new int[]{1, 4, 2, 1}, 3));
        assertEquals(6L, solution.countSubarrays(new int[]{5, 5, 5}, 1));
    }
}
