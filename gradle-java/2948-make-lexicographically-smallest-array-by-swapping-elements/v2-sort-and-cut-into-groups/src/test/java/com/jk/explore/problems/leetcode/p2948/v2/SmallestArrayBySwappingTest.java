package com.jk.explore.problems.leetcode.p2948.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SmallestArrayBySwappingTest {

    private final SmallestArrayBySwapping solution = new SmallestArrayBySwapping();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, 3, 5, 8, 9}, solution.lexicographicallySmallestArray(new int[]{1, 5, 3, 9, 8}, 2));
        assertArrayEquals(new int[]{1, 6, 7, 18, 1, 2}, solution.lexicographicallySmallestArray(new int[]{1, 7, 6, 18, 2, 1}, 3));
        assertArrayEquals(new int[]{1, 7, 28, 19, 10}, solution.lexicographicallySmallestArray(new int[]{1, 7, 28, 19, 10}, 3));
        assertArrayEquals(new int[]{5}, solution.lexicographicallySmallestArray(new int[]{5}, 1));
    }
}
