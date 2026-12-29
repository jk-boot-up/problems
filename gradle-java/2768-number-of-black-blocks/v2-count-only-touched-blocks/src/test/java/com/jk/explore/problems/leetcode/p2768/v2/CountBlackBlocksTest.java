package com.jk.explore.problems.leetcode.p2768.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CountBlackBlocksTest {

    private final CountBlackBlocks solution = new CountBlackBlocks();

    @Test
    void examples() {
        assertArrayEquals(new long[]{3, 1, 0, 0, 0}, solution.countBlackBlocks(3, 3, new int[][]{{0, 0}}));
        assertArrayEquals(new long[]{0, 2, 2, 0, 0}, solution.countBlackBlocks(3, 3, new int[][]{{0, 0}, {1, 1}, {0, 2}}));
        assertArrayEquals(new long[]{0, 0, 0, 0, 1}, solution.countBlackBlocks(2, 2, new int[][]{{0, 0}, {1, 1}, {0, 1}, {1, 0}}));
        assertArrayEquals(new long[]{12, 0, 0, 0, 0}, solution.countBlackBlocks(4, 5, new int[][]{}));
    }
}
