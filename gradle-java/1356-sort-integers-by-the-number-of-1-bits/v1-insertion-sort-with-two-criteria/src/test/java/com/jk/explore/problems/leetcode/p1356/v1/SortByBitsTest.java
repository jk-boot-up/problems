package com.jk.explore.problems.leetcode.p1356.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SortByBitsTest {

    private final SortByBits solution = new SortByBits();

    @Test
    void examples() {
        assertArrayEquals(new int[]{0, 1, 2, 4, 8, 3, 5, 6, 7}, solution.sortByBits(new int[]{0, 1, 2, 3, 4, 5, 6, 7, 8}));
        assertArrayEquals(new int[]{1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024}, solution.sortByBits(new int[]{1024, 512, 256, 128, 64, 32, 16, 8, 4, 2, 1}));
        assertArrayEquals(new int[]{10000, 10000}, solution.sortByBits(new int[]{10000, 10000}));
    }
}
