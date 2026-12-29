package com.jk.explore.problems.leetcode.p1920.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ArrayFromPermutationTest {

    private final ArrayFromPermutation solution = new ArrayFromPermutation();

    @Test
    void examples() {
        assertArrayEquals(new int[]{0, 1, 2, 4, 5, 3}, solution.buildArray(new int[]{0, 2, 1, 5, 3, 4}));
        assertArrayEquals(new int[]{4, 5, 0, 1, 2, 3}, solution.buildArray(new int[]{5, 0, 1, 2, 3, 4}));
        assertArrayEquals(new int[]{0}, solution.buildArray(new int[]{0}));
    }
}
