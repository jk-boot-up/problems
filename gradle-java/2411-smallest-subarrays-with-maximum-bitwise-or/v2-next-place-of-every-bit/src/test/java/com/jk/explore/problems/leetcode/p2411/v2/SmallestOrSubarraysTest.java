package com.jk.explore.problems.leetcode.p2411.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SmallestOrSubarraysTest {

    private final SmallestOrSubarrays solution = new SmallestOrSubarrays();

    @Test
    void examples() {
        assertArrayEquals(new int[]{3, 3, 2, 2, 1}, solution.smallestSubarrays(new int[]{1, 0, 2, 1, 3}));
        assertArrayEquals(new int[]{2, 1}, solution.smallestSubarrays(new int[]{1, 2}));
        assertArrayEquals(new int[]{1, 1}, solution.smallestSubarrays(new int[]{0, 0}));
    }
}
