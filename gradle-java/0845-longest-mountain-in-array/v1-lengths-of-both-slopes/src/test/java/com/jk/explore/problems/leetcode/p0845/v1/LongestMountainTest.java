package com.jk.explore.problems.leetcode.p0845.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LongestMountainTest {

    private final LongestMountain solution = new LongestMountain();

    @Test
    void examples() {
        assertEquals(5, solution.longestMountain(new int[]{2, 1, 4, 7, 3, 2, 5}));
        assertEquals(0, solution.longestMountain(new int[]{2, 2, 2}));
        assertEquals(0, solution.longestMountain(new int[]{1, 2, 3}));
        assertEquals(3, solution.longestMountain(new int[]{0, 1, 0, 1, 0}));
    }
}
