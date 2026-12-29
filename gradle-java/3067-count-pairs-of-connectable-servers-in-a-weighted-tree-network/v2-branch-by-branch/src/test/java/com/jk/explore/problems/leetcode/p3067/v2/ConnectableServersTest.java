package com.jk.explore.problems.leetcode.p3067.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ConnectableServersTest {

    private final ConnectableServers solution = new ConnectableServers();

    @Test
    void examples() {
        assertArrayEquals(new int[]{0, 4, 6, 6, 4, 0}, solution.countPairsOfConnectableServers(new int[][]{{0, 1, 1}, {1, 2, 5}, {2, 3, 13}, {3, 4, 9}, {4, 5, 2}}, 1));
        assertArrayEquals(new int[]{2, 0, 0, 0, 0, 0, 2}, solution.countPairsOfConnectableServers(new int[][]{{0, 6, 3}, {6, 5, 3}, {0, 3, 1}, {3, 2, 7}, {3, 1, 6}, {3, 4, 2}}, 3));
        assertArrayEquals(new int[]{0, 0}, solution.countPairsOfConnectableServers(new int[][]{{0, 1, 4}}, 2));
    }
}
