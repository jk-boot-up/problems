package com.jk.explore.problems.leetcode.p2747.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ZeroRequestServersTest {

    private final ZeroRequestServers solution = new ZeroRequestServers();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, 2}, solution.countServers(3, new int[][]{{1, 3}, {2, 6}, {1, 5}}, 5, new int[]{10, 11}));
        assertArrayEquals(new int[]{0, 1}, solution.countServers(3, new int[][]{{2, 4}, {2, 1}, {1, 2}, {3, 1}}, 2, new int[]{3, 4}));
        assertArrayEquals(new int[]{1, 2, 0}, solution.countServers(2, new int[][]{{1, 3}, {2, 9}, {1, 8}}, 2, new int[]{4, 6, 10}));
    }
}
