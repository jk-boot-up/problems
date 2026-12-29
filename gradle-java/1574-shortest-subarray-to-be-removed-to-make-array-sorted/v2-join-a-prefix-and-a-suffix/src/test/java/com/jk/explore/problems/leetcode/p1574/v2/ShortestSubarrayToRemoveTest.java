package com.jk.explore.problems.leetcode.p1574.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ShortestSubarrayToRemoveTest {

    private final ShortestSubarrayToRemove solution = new ShortestSubarrayToRemove();

    @Test
    void examples() {
        assertEquals(3, solution.findLengthOfShortestSubarray(new int[]{1, 2, 3, 10, 4, 2, 3, 5}));
        assertEquals(4, solution.findLengthOfShortestSubarray(new int[]{5, 4, 3, 2, 1}));
        assertEquals(0, solution.findLengthOfShortestSubarray(new int[]{1, 2, 3}));
        assertEquals(1, solution.findLengthOfShortestSubarray(new int[]{1, 3, 2, 4}));
        assertEquals(0, solution.findLengthOfShortestSubarray(new int[]{7}));
    }
}
