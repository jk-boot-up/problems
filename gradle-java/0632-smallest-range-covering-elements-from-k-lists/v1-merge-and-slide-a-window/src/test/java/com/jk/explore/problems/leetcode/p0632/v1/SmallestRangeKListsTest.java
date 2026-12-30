package com.jk.explore.problems.leetcode.p0632.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class SmallestRangeKListsTest {

    private final SmallestRangeKLists solution = new SmallestRangeKLists();

    @Test
    void examples() {
        assertArrayEquals(new int[]{20, 24}, solution.smallestRange(List.of(List.of(4, 10, 15, 24, 26), List.of(0, 9, 12, 20), List.of(5, 18, 22, 30))));
        assertArrayEquals(new int[]{1, 1}, solution.smallestRange(List.of(List.of(1, 2, 3), List.of(1, 2, 3), List.of(1, 2, 3))));
        assertArrayEquals(new int[]{7, 7}, solution.smallestRange(List.of(List.of(7))));
        assertArrayEquals(new int[]{3, 10}, solution.smallestRange(List.of(List.of(1, 3), List.of(10, 20))));
    }
}
