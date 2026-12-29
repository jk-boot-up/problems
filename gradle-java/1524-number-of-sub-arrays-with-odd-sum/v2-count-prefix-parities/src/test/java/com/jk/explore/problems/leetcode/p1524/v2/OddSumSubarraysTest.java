package com.jk.explore.problems.leetcode.p1524.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class OddSumSubarraysTest {

    private final OddSumSubarrays solution = new OddSumSubarrays();

    @Test
    void examples() {
        assertEquals(4, solution.numOfSubarrays(new int[]{1, 3, 5}));
        assertEquals(0, solution.numOfSubarrays(new int[]{2, 4, 6}));
        assertEquals(16, solution.numOfSubarrays(new int[]{1, 2, 3, 4, 5, 6, 7}));
    }
}
