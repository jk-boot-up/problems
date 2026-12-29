package com.jk.explore.problems.leetcode.p2537.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class GoodSubarraysWithPairsTest {

    private final GoodSubarraysWithPairs solution = new GoodSubarraysWithPairs();

    @Test
    void examples() {
        assertEquals(1L, solution.countGood(new int[]{1, 1, 1, 1, 1}, 10));
        assertEquals(4L, solution.countGood(new int[]{3, 1, 4, 3, 2, 2, 4}, 2));
        assertEquals(0L, solution.countGood(new int[]{1, 2, 3}, 1));
        assertEquals(3L, solution.countGood(new int[]{1, 1, 1}, 1));
    }
}
