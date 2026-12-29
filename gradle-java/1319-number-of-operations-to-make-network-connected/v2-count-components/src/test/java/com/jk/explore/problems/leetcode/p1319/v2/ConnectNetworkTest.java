package com.jk.explore.problems.leetcode.p1319.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ConnectNetworkTest {

    private final ConnectNetwork solution = new ConnectNetwork();

    @Test
    void examples() {
        assertEquals(1, solution.makeConnected(4, new int[][]{{0, 1}, {0, 2}, {1, 2}}));
        assertEquals(2, solution.makeConnected(6, new int[][]{{0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}}));
        assertEquals(-1, solution.makeConnected(6, new int[][]{{0, 1}, {0, 2}, {0, 3}, {1, 2}}));
        assertEquals(0, solution.makeConnected(1, new int[][]{}));
    }
}
