package com.jk.explore.problems.leetcode.p2058.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CriticalPointsTest {

    private final CriticalPoints solution = new CriticalPoints();

    @Test
    void examples() {
        assertArrayEquals(new int[]{-1, -1}, solution.nodesBetweenCriticalPoints(ListNode.of(3, 1)));
        assertArrayEquals(new int[]{1, 3}, solution.nodesBetweenCriticalPoints(ListNode.of(5, 3, 1, 2, 5, 1, 2)));
        assertArrayEquals(new int[]{3, 3}, solution.nodesBetweenCriticalPoints(ListNode.of(1, 3, 2, 2, 3, 2, 2, 2, 7)));
        assertArrayEquals(new int[]{-1, -1}, solution.nodesBetweenCriticalPoints(ListNode.of(1, 3, 2)));
    }
}
