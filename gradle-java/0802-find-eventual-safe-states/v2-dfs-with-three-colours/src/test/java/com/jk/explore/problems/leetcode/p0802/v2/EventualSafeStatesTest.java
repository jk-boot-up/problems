package com.jk.explore.problems.leetcode.p0802.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class EventualSafeStatesTest {

    private final EventualSafeStates solution = new EventualSafeStates();

    @Test
    void examples() {
        assertEquals(List.of(2, 4, 5, 6), solution.eventualSafeNodes(new int[][]{{1, 2}, {2, 3}, {5}, {0}, {5}, {}, {}}));
        assertEquals(List.of(4), solution.eventualSafeNodes(new int[][]{{1, 2, 3, 4}, {1, 2}, {3, 4}, {0, 4}, {}}));
        assertEquals(List.of(), solution.eventualSafeNodes(new int[][]{{0}}));
    }
}
