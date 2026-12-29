package com.jk.explore.problems.leetcode.p2444.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class FixedBoundSubarraysTest {

    private final FixedBoundSubarrays solution = new FixedBoundSubarrays();

    @Test
    void examples() {
        assertEquals(2L, solution.countSubarrays(new int[]{1, 3, 5, 2, 7, 5}, 1, 5));
        assertEquals(10L, solution.countSubarrays(new int[]{1, 1, 1, 1}, 1, 1));
        assertEquals(0L, solution.countSubarrays(new int[]{4, 3}, 3, 5));
        assertEquals(4L, solution.countSubarrays(new int[]{2, 1, 5, 3}, 1, 5));
    }
}
