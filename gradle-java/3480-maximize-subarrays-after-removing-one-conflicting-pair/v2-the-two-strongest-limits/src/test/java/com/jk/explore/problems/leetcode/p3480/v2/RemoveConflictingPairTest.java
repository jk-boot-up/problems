package com.jk.explore.problems.leetcode.p3480.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RemoveConflictingPairTest {

    private final RemoveConflictingPair solution = new RemoveConflictingPair();

    @Test
    void examples() {
        assertEquals(9L, solution.maxSubarrays(4, new int[][]{{2, 3}, {1, 4}}));
        assertEquals(12L, solution.maxSubarrays(5, new int[][]{{1, 2}, {2, 5}, {3, 5}}));
        assertEquals(3L, solution.maxSubarrays(2, new int[][]{{2, 1}}));
    }
}
