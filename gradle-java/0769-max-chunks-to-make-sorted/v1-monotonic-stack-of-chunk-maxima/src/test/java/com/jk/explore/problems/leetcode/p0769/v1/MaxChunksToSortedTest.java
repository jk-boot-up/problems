package com.jk.explore.problems.leetcode.p0769.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MaxChunksToSortedTest {

    private final MaxChunksToSorted solution = new MaxChunksToSorted();

    @Test
    void examples() {
        assertEquals(1, solution.maxChunksToSorted(new int[]{4, 3, 2, 1, 0}));
        assertEquals(4, solution.maxChunksToSorted(new int[]{1, 0, 2, 3, 4}));
        assertEquals(2, solution.maxChunksToSorted(new int[]{2, 0, 1, 4, 3}));
    }
}
