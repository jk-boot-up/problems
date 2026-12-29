package com.jk.explore.problems.leetcode.p1000.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MergeStonesTest {

    private final MergeStones solution = new MergeStones();

    @Test
    void examples() {
        assertEquals(20, solution.mergeStones(new int[]{3, 2, 4, 1}, 2));
        assertEquals(-1, solution.mergeStones(new int[]{3, 2, 4, 1}, 3));
        assertEquals(25, solution.mergeStones(new int[]{3, 5, 1, 2, 6}, 3));
        assertEquals(0, solution.mergeStones(new int[]{7}, 5));
    }
}
