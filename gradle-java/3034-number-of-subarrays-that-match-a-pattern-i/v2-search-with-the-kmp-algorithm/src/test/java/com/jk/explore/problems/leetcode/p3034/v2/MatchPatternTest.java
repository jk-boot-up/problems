package com.jk.explore.problems.leetcode.p3034.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MatchPatternTest {

    private final MatchPattern solution = new MatchPattern();

    @Test
    void examples() {
        assertEquals(4, solution.countMatchingSubarrays(new int[]{1, 2, 3, 4, 5, 6}, new int[]{1, 1}));
        assertEquals(2, solution.countMatchingSubarrays(new int[]{1, 4, 4, 1, 3, 5, 5, 3}, new int[]{1, 0, -1}));
        assertEquals(2, solution.countMatchingSubarrays(new int[]{3, 3, 2, 2}, new int[]{0}));
    }
}
