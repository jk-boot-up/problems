package com.jk.explore.problems.leetcode.p1122.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RelativeSortArrayTest {

    private final RelativeSortArray solution = new RelativeSortArray();

    @Test
    void examples() {
        assertArrayEquals(new int[]{2, 2, 2, 1, 4, 3, 3, 9, 6, 7, 19}, solution.relativeSortArray(new int[]{2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19}, new int[]{2, 1, 4, 3, 9, 6}));
        assertArrayEquals(new int[]{22, 28, 8, 6, 17, 44}, solution.relativeSortArray(new int[]{28, 6, 22, 8, 44, 17}, new int[]{22, 28, 8, 6}));
        assertArrayEquals(new int[]{5, 1, 3}, solution.relativeSortArray(new int[]{3, 1, 5}, new int[]{5}));
    }
}
