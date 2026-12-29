package com.jk.explore.problems.leetcode.p0768.v3;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaxChunksSortedTest {

    private final MaxChunksSorted solution = new MaxChunksSorted();

    @Test
    void examples() {
        assertEquals(1, solution.maxChunksToSorted(new int[]{5, 4, 3, 2, 1}));
        assertEquals(4, solution.maxChunksToSorted(new int[]{2, 1, 3, 4, 4}));
        assertEquals(1, solution.maxChunksToSorted(new int[]{7}));
        assertEquals(3, solution.maxChunksToSorted(new int[]{1, 4, 2, 3, 6, 5}));
    }
}
