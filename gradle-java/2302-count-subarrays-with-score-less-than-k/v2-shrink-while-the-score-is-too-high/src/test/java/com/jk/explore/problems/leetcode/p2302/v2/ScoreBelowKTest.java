package com.jk.explore.problems.leetcode.p2302.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ScoreBelowKTest {

    private final ScoreBelowK solution = new ScoreBelowK();

    @Test
    void examples() {
        assertEquals(6L, solution.countSubarrays(new int[]{2, 1, 4, 3, 5}, 10));
        assertEquals(5L, solution.countSubarrays(new int[]{1, 1, 1}, 5));
        assertEquals(0L, solution.countSubarrays(new int[]{3, 4}, 1));
    }
}
