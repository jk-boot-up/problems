package com.jk.explore.problems.leetcode.p3314.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class MinimumBitwiseArrayTest {

    private final MinimumBitwiseArray solution = new MinimumBitwiseArray();

    @Test
    void examples() {
        assertArrayEquals(new int[]{-1, 1, 4, 3}, solution.minBitwiseArray(List.of(2, 3, 5, 7)));
        assertArrayEquals(new int[]{9, 12, 15}, solution.minBitwiseArray(List.of(11, 13, 31)));
        assertArrayEquals(new int[]{975}, solution.minBitwiseArray(List.of(991)));
    }
}
