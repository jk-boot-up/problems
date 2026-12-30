package com.jk.explore.problems.leetcode.p1606.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class BusiestServersTest {

    private final BusiestServers solution = new BusiestServers();

    @Test
    void examples() {
        assertEquals(List.of(1), solution.busiestServers(3, new int[]{1, 2, 3, 4, 5}, new int[]{5, 2, 3, 3, 3}));
        assertEquals(List.of(0), solution.busiestServers(3, new int[]{1, 2, 3, 4}, new int[]{1, 2, 1, 2}));
        assertEquals(List.of(0, 1, 2), solution.busiestServers(3, new int[]{1, 2, 3}, new int[]{10, 12, 11}));
        assertEquals(List.of(1), solution.busiestServers(3, new int[]{1, 2, 3, 4, 8, 9, 10}, new int[]{5, 2, 10, 3, 1, 2, 2}));
    }
}
